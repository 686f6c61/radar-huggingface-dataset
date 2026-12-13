# Swight5/Moonburst-CTX-Vanguard-3.0

## Resumen

Moonburst-CTX-Vanguard-3.0 es un paquete compacto de adaptadores y codigo de integracion publicado por el usuario Swight5 (firmado como Chuck) bajo licencia Apache 2.0. No es un modelo completo, sino un adaptador DoRA entrenado junto con un checkpoint de reflexion local y scripts Python para su uso. Esta orientado a tareas de vision concretas: pointing (señalizacion de objetos en imagen) y counting (conteo). El paquete esta empaquetado en formato MLX para Apple Silicon y requiere un modelo padre cuantizado a 4 bits que debe obtenerse por separado.

El repositorio pesa 0,3 GB e incluye pesos divididos en partes binarias que deben reconstruirse mediante el script `restore_weights.py`, que une los fragmentos y verifica los digests de los safetensors originales. La inferencia de alta resolucion depende de un modelo padre cuantizado compatible y de su procesador, que no se incluyen en el paquete. No se incluye ningun servicio de razonamiento.

La relevancia de esta ficha es limitada: se trata de un artefacto experimental con cero descargas y cero likes en el momento de la consulta, sin model card completa sobre arquitectura base, idiomas o composicion del entrenamiento. Los resultados publicados por el autor muestran que el sistema empeoro respecto a su linea base zero-shot en las dos tareas principales, lo que conviene tener en cuenta antes de evaluarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA sobre modelo padre no especificado (paquete MLX) |
| Parametros totales | No disponible (82.053.641 parametros de adaptador segun el training receipt) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El padre requerido es de 4 bits; el adaptador se distribuye en safetensors divididos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors divididos en partes binarias, reconstruidos con `restore_weights.py`; integracion MLX |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo padre. El paquete contiene un adaptador DoRA (Weight-Decomposed Low-Rank Adaptation) entrenado sobre un modelo base de vision-lenguaje no identificado, junto con un checkpoint de reflexion local separado y codigo de integracion Python. El autor indica que los totales logicos historicos incluyen componentes externos y no deben interpretarse como recuento de parametros activos.

El training receipt registra 82.053.641 parametros de adaptador y un pico de memoria de 15,283 GB durante el entrenamiento. La procedencia completa de las entradas de entrenamiento se declara incompleta. No se especifican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. El paquete esta etiquetado como "Wave 3" y orientado especificamente a pointing y counting.

## Capacidades

- Señalizacion de puntos sobre objetos en imagenes (pointing), mediante el metodo `predict_pointbench_points`.
- Conteo de objetos en imagenes (counting).
- Deteccion de objetos con cajas, evaluada con la metrica COCO Ref@50 (interseccion sobre union mayor o igual a 0,5).
- Procesamiento image-text-to-text: acepta una imagen y una instruccion textual en ingles (por ejemplo, "Point to each cup.").
- Integracion local en Apple Silicon mediante MLX, Transformers, PyTorch, NumPy y Pillow.
- Checkpoint de reflexion local separado, sin servicio de razonamiento incluido.
- No se documentan capacidades de tool calling, agentes, generacion de codigo, matematicas ni multilingues.

## Casos de uso

- Prototipado de pointing en imagenes sobre Mac con Apple Silicon: el paquete MLX permite cargar el adaptador y ejecutar `predict_pointbench_points` sobre imagenes locales para experimentar con señalizacion de objetos.
- Conteo asistido en imagenes controladas: util para explorar la tarea de counting en escenarios con pocos objetos y condiciones similares a las del conjunto de evaluacion, aceptando la precision registrada del 58,67%.
- Investigacion sobre adaptadores DoRA en vision-lenguaje: el paquete sirve como material de estudio para analizar el efecto de un adaptador de 82 millones de parametros sobre un padre cuantizado a 4 bits.
- Reproduccion de evaluaciones historicas: con el padre compatible y las variables de entorno `MOONBURST_V3_SYSTEM2_DIR` y `MOONBURST_V3_ADAPTER_DIR`, se pueden intentar reproducir las rutas de benchmark documentadas, aunque el autor advierte que el paquete compacto no reproduce todas ellas.
- Deteccion de objetos con cajas en imagenes cotidianas: el pipeline dual alcanzo 438/500 en COCO Ref@50, adecuado para experimentacion no critica.
- Analisis de casos de fallo: el repositorio incluye `FAILURE_CASES.md`, util para estudiar donde falla el adaptador antes de plantear mejoras.

## Benchmarks y rendimiento

Resultados registrados por el autor. Son resultados historicos del sistema completo, no del adaptador aislado.

| Tarea | Correctos | Precision | Linea base zero-shot |
|---|---:|---:|---:|
| PointBench | 651/982 | 66,29% | 695/982 |
| Counting subset | 115/196 | 58,67% | 123/196 |
| COCO dual Ref@50 | 438/500 | 87,60% | 443/500 |

En las tres metricas el sistema entrenado queda por debajo de su linea base zero-shot. El autor lo reconoce explicitamente en la model card.

## Requisitos de hardware

- Entorno compatible con Apple Silicon y MLX; el paquete no esta pensado para CUDA.
- Pico de memoria de entrenamiento registrado: 15,283 GB.
- VRAM estimada para inferencia: no disponible; depende del modelo padre cuantizado a 4 bits, que no se incluye.
- GPU recomendadas: no disponibles; el flujo documentado es local en Apple Silicon.
- Cabe en GPU consumer: no confirmado; el requisito real es el padre de 4 bits mas el adaptador.
- Despliegue: carga via `AutoModel.from_pretrained` con `trust_remote_code=True` y `local_files_only=True`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Espacio en disco: prever una segunda copia de los pesos durante la reconstruccion con `restore_weights.py`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica el modelo padre ni modelos comparables de la misma categoria (pointing y counting con adaptadores sobre vision-lenguaje en MLX).

## Limitaciones y advertencias

- El paquete no es un modelo autonomo: requiere un padre cuantizado a 4 bits obtenido por separado y su procesador.
- El ejemplo de integracion no ha sido revalidado contra una instalacion limpia del padre, segun el propio autor.
- El paquete compacto no reproduce todas las rutas de benchmark.
- El sistema entrenado rinde peor que la linea base zero-shot en PointBench, counting y COCO Ref@50.
- La procedencia completa de los datos de entrenamiento se declara incompleta.
- El autor advierte explicitamente de no usar el modelo para decisiones de emergencia.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- Cero descargas y cero likes en el momento de la consulta; sin validacion independiente.
- Uso comercial permitido por Apache 2.0, pero conviene revisar `THIRD_PARTY_NOTICES.txt` por creditos de datos de terceros.
- El codigo de integracion debe revisarse antes de habilitarlo, tal como indica el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Swight5/Moonburst-CTX-Vanguard-3.0
- Discusiones: https://huggingface.co/Swight5/Moonburst-CTX-Vanguard-3.0/discussions
- Casos de fallo: FAILURE_CASES.md (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Creditos de datos: THIRD_PARTY_NOTICES.txt (en el repositorio)
- Pesos y digests: weights.json (en el repositorio)
