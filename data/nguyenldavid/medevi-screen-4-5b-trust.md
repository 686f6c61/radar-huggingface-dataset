# nguyenldavid/medevi-screen-4.5b-trust

## Resumen

Medevi-Screen 4.5B Trust es un modelo especializado en el cribado (screening) de titulos y resumenes para revisiones sistematicas biomedicas. Lo desarrolla el usuario de Hugging Face nguyenldavid y se construye como un ajuste fino del modelo base `perplexity-ai/pplx-decider-flash-v1.3` (licencia Apache 2.0). Su proposito es automatizar una de las fases mas costosas de una revision sistematica: decidir que citas recuperadas en una busqueda bibliografica deben pasar a lectura a texto completo y cuales pueden excluirse con seguridad.

El modelo emplea un backbone de texto Qwen3.5 de 4,5 mil millones de parametros con atencion hibrida (GatedDeltaNet y atencion completa bidireccional no causal), sobre el que se aplica un adaptador LoRA de rango 64 y dos cabezas de clasificacion. La innovacion principal es el entrenamiento TRUST con penalizacion de descartes, que busca maximizar la especificidad (exclusiones correctas) manteniendo una sensibilidad de al menos el 99 %, de modo que apenas se pierdan estudios relevantes.

Es relevante porque ofrece un punto de operacion conservador pensado para uso real en produccion: en el conjunto externo `titan_test` alcanza una sensibilidad del 99,61 % con una especificidad del 30,62 %, lo que permite descartar automaticamente cerca de un tercio de las citas irrelevantes sin comprometer la exhaustividad. Todo ello cabe en una sola GPU de 16-24 GB en bfloat16, con un pico de VRAM de 11,87 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 hybrid-attention (GatedDeltaNet + atencion completa bidireccional no causal) con LoRA r=64, alpha=128 y dos cabezas de clasificacion |
| Parametros totales | 4,5 mil millones |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens (presupuestos: titulo 96, objetivo 128, criterios total 320, por criterio 64, hasta 16 criterios) |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`medevi_adapter.safetensors`, 465,1 MiB; se descarga y fusiona el modelo base en carga) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5 de 4,5B, un transformer con atencion hibrida que combina capas GatedDeltaNet (atencion lineal) con atencion completa. En este ajuste la atencion completa se configura como bidireccional no causal, lo que permite que cada token del titulo y el resumen atienda al conjunto completo de la entrada (objetivo y criterios incluidos) en lugar de solo al pasado. Sobre el backbone se aplica un adaptador LoRA de rango 64 y alpha 128, con dos cabezas de clasificacion dedicadas; el adaptador y las cabezas se fusionan automaticamente en PyTorch puro al cargar, sin necesidad de la libreria `peft`.

El entrenamiento combina una perdida focal asimetrica centrada en la cola (tail-focused), una perdida de ranking global listwise entre GPUs y el esquema propietario TRUST de penalizacion de descartes en bucle cerrado, con `max_seq_len=1024`. El objetivo de este diseno es empujar el punto de operacion hacia alta sensibilidad (>=99 %) maximizando la especificidad. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, por lo que esos datos no estan disponibles.

## Capacidades

- Clasificacion binaria de citas (incluir/excluir) para cribado de titulos y resumenes en revisiones sistematicas.
- Puntuacion de relevancia condicionada al objetivo de la revision y a los criterios de elegibilidad proporcionados (hasta 16 criterios).
- Puntos de operacion predefinidos (`val_lcb_tau99` para sensibilidad >=99 %, `val_eq_tau99` para sensibilidad equilibrada).
- Procesamiento por lotes de citas con API `model.screen(...)` que devuelve resultados por registro.
- Extraccion de caracteristicas (pipeline `feature-extraction` / `text-classification`).
- Capacidad multilingue: no disponible (solo ingles declarado).
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponible.

## Casos de uso

- Cribado inicial en revisiones sistematicas biomedicas: dado un objetivo y unos criterios, el modelo ordena y clasifica miles de citas recuperadas de PubMed o Embase, descartando automaticamente las claramente irrelevantes con un punto de operacion de sensibilidad >=99 %.
- Triaje previo a lectura a texto completo: al descartar cerca del 30 % de las citas con alta seguridad, reduce el volumen de trabajo manual del revisor humano sin sacrificar estudios relevantes.
- Actualizaciones de revisiones vivas (living reviews): permite reejecutar el cribado sobre nuevas busquedas periodicas de forma economica (12,54 minutos por 10.000 citas en una L40S).
- Revisiones rapidas en contextos de urgencia (por ejemplo, sintesis de evidencia durante brotes): el modelo acelera la fase de seleccion manteniendo trazabilidad del punto de operacion elegido.
- Prefiltrado en pipelines de mineria de literatura: integrado como etapa previa a modelos de extraccion de datos o de evaluacion de calidad, reduce el coste computacional de las fases posteriores.
- Investigacion metodologica sobre automatizacion del cribado: sirve como referencia de alto rendimiento (ROC-AUC 0,8840 en `titan_test`) para comparar tecnicas de aprendizaje activo o de ranking en revisiones sistematicas.

## Benchmarks y rendimiento

Resultados verificados bajo protocolo de desenmascaramiento pre-registrado y sin ajuste de umbrales en los conjuntos de test:

| Split | ROC-AUC por revision | Oracle Spec@99 | WSS@95 | Global Spec@99 | Blind Sens/Spec (`val_lcb_tau99`) |
|---|---:|---:|---:|---:|---|
| `titan_test` (3.635 revisiones / 428.596 registros) | 0,8840 | 0,6959 | 0,4931 | 0,3816 | 99,61 % / 30,62 % |
| `internal_test` (1.001 revisiones / 63.098 registros) | 0,8935 | 0,7281 | 0,5176 | 0,4192 | 99,75 % / 28,47 % |
| `val` (326 revisiones / 24.508 registros) | 0,8810 | 0,7225 | 0,5133 | 0,3549 | 99,45 % / 31,69 % |

Rendimiento de inferencia (1.500 citas reales, 1x NVIDIA L40S 48 GB, bfloat16, batch_size=32, max_seq_len=1024):

| Hardware y precision | Latencia (ms/cita) | Throughput (citas/s) | Tiempo por 10.000 citas | VRAM pico |
|---|---:|---:|---:|---:|
| 1x NVIDIA L40S (BF16) | 75,26 ms | 13,3 citas/s | 12,54 min | 11,87 GB |

## Requisitos de hardware

- VRAM estimada: 11,87 GB de pico en bfloat16 con batch_size=32 (mas el modelo base fusionado en memoria).
- GPU recomendadas: cualquier GPU unica de 16-24 GB o superior; la model card cita RTX 4090, L4, L40S y A100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM (por ejemplo RTX 4090); en tarjetas de 8-12 GB no esta garantizado segun los datos disponibles.
- Opciones de despliegue: `transformers>=5.0` con `torch>=2.6`, `safetensors`, `huggingface_hub` y `accelerate` opcional; kernels acelerados de GatedDeltaNet via `flash-linear-attention` en CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 75,26 ms por cita y 13,3 citas/s en una L40S; 12,54 minutos por cada 10.000 citas.

## Comparativa con modelos similares

Comparacion dentro de la propia familia Medevi-Screen:

| Modelo | Tamano / huella | Computo | Velocidad (10k citas) | ROC-AUC (`titan_test`) | Sens/Spec (`val_lcb_tau99`) |
|---|---|---|---:|---:|---|
| Lite-Edge | 13,4 MB INT8 ONNX | CPU (4-16 hilos) | 2,26 min (4t) / 1,09 min (16t) | 0,8278 | 99,37 % / 23,98 % |
| Lite-Flagship Full | 116,9 MB INT8 ONNX | CPU (4-16 hilos) | 20,96 min (4t) / 7,30 min (16t) | 0,8736 | 99,57 % / 28,21 % |
| Medevi-4.5B Trust | 4,5B BF16 (adaptador 465 MB) | 1x GPU (>=16 GB) | 12,54 min (1x L40S) | 0,8840 | 99,61 % / 30,62 % |
| Medevi-26B Flagship | 26,1B BF16 (adaptador 1,66 GB) | 1x 80 GB o 2x 48 GB | 50,20 min (2x L40S) | 0,8926 | 99,76 % / 28,34 % |

No se dispone de comparacion con modelos de cribado externos a esta familia en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara capacidad multilingue.
- Es un clasificador especializado, no un modelo generativo de proposito general: no admite tool calling, agentes ni razonamiento multi-paso.
- La ventana de contexto es de 1024 tokens con presupuestos fijos por campo; resumenes o criterios muy largos pueden truncarse.
- Riesgo de falsos negativos: aunque el punto de operacion busca sensibilidad >=99 %, cualquier descarte automatico en una revision sistematica debe tratarse como asistencia y no como sustitucion de la revision humana.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permite uso comercial; el modelo base `perplexity-ai/pplx-decider-flash-v1.3` tambien es Apache 2.0.
- Requiere `trust_remote_code=True` y `transformers>=5.0`, lo que implica ejecutar codigo remoto del repositorio.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- La fecha de creacion indicada (2026-12-08) es futura respecto a la mayoria de referencias, lo que conviene verificar antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nguyenldavid/medevi-screen-4.5b-trust
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Variante Lite-Edge: https://huggingface.co/nguyenldavid/medevi-screen-lite-edge
- Variante Lite-Flagship Full: https://huggingface.co/nguyenldavid/medevi-screen-lite-flagship-full
- Variante 26B Flagship: https://huggingface.co/nguyenldavid/medevi-screen-26b-flagship
