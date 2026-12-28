# porkr/Muse-Glimmer-1.5-30B-OBLITERATED-NVFP4-assistant

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED-NVFP4-assistant es un drafter especulativo de tipo DFlash-2, cuantizado a 4 bits en formato W4A16_NVFP4 y destilado con QAT (quantization-aware distillation) para alinearse con el modelo objetivo OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED. Lo publica el usuario porkr en Hugging Face y deriva del checkpoint base meta-models/Muse-Glimmer-1.5-30B-assistant, un drafter paralelo de 5 capas en BF16 (5,54 GB). Su función no es generar texto por sí mismo, sino proponer árboles de tokens candidatos que el modelo de 30B verifica de forma estrictamente sin pérdida mediante rejection sampling, de modo que la distribución final del objetivo se preserva exactamente.

El problema que resuelve es la deriva de distribución que aparece cuando el modelo objetivo ha sufrido abliteration y edición de pesos en las capas L8..L51: esas modificaciones afectan a 4 de las 5 capas de tap intermedias del drafter (L13, L25, L37 y L49), degradando la aceptación de borradores y, por tanto, el throughput en tokens por segundo. Re-destilar el drafter contra el maestro OBLITERATED recupera esa tasa de aceptación sin comprometer la calidad de salida.

Es relevante porque combina tres técnicas poco habituales en un mismo artefacto: cuantización NVFP4 (E2M1 con escalas de grupo de 16 en F8_E4M3 y weight_scale_2 en F32), destilación con STE consciente de cuantización y refinamiento del codebook bilineal del CandidateSelector. El repo ocupa 1,9 GB y está pensado para GPUs NVIDIA Blackwell (sm_121a GB10 / sm_120a), con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas en paralelo (drafter especulativo DFlash-2) con adaptador de features NVFP4 de 5 taps, convoluciones agrupadas de 2 taps en atencion y MLP, y CandidateSelector bilineal |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16_NVFP4 (E2M1 de 4 bits, escalas de grupo de 16 en F8_E4M3, weight_scale_2 en F32); modulos de alta precision en BF16/FP8 (RMSNorms, attention_conv, mlp_conv, hidden_projection); codebooks del CandidateSelector en BF16 |
| Idiomas soportados | No disponible (el campo de idiomas del repo no esta cumplimentado) |
| Licencia | Apache 2.0, conservando NOTICE y USAGE_POLICY.md con atribucion a OBLITERATUS (Pliny the Liberator y LYSIOS) y a Meta Platforms, Inc. |
| Formato de pesos | safetensors (1,84 GiB de drafter segun la model card; 1,9 GB de tamano total del repo) |

## Arquitectura y entrenamiento

El drafter es una red de 5 capas en paralelo que produce borradores multi-paso para verificacion en arbol. Sobre el backbone se anaden modulos de convulsion agrupada de 2 taps (attention_conv y mlp_conv), un adaptador de features NVFP4 de 5 taps con matriz fc de dimensiones [6656, 33280], y un CandidateSelector que puntua continuaciones mediante score(c | prev, h_s) = unary_16[c] + <succ_cb[c], pred_cb[prev] * g_proj(h_s)>, con dos codebooks BF16 de forma [202048, 256] sobre un vocabulario de 202.048 tokens con logit softcap de 20 * tanh(raw * mult / 20).

El entrenamiento se hizo sobre 619.918 tokens del maestro OBLITERATED-FP8, repartidos en 13 shards de streaming de 3,2 GB en Stage 2, un conjunto on-policy de 104.180 tokens en Stage 1 y 15.436 tokens de validacion estrictamente separados. Los datos combinan rollouts on-policy de arbol especulativo (tool calls agenticos, depuracion multi-turno, analisis de seguridad y red team, STEM y matematicas) con ventanas reales de codigo fuente en C++, CUDA, Python y Rust. Stage 2 consistio en 1.087 pasos de QAT del backbone W4A16_NVFP4 durante 3 epocas, con tasas de aprendizaje diferenciales por precision (1,5e-5 en modulos BF16/FP8, 2,0e-6 en fc y 8,0e-7 en el backbone NVFP4) y EMA en FP32 con decaimiento 0,992, compartiendo weight_scale_2 entre (q_proj, k_proj, v_proj) y entre (gate_proj, up_proj) dentro del STE. La perdida minimiza directamente 1 - sumatorio sobre Top16 de min(p, q) junto con una KL de recall unario Top-96 que preserva la escala. Stage 2b refino los codebooks bilineales del CandidateSelector en BF16 puro durante 725 pasos (361 s).

Las tres dificultades tecnicas que la model card identifica son el chatter en los umbrales de bin E2M1 con solo 8 niveles no negativos, el aplastamiento de colas por el logit softcap (una KL sobre las 202.048 clases fuerza a comprimir el rango dinamico de los tokens top que luego top_k=64 / top_p=0,95 anula), y el cuello de botella de los codebooks congelados, que deja miscalibradas las probabilidades de arista del arbol de verificacion.

## Capacidades

- Generacion de borradores especulativos multi-paso y construccion de arboles de verificacion para decodificacion especulativa sin perdida sobre el modelo objetivo OBLITERATED.
- No es un modelo generativo autonomo: su salida se verifica contra el modelo de 30B, por lo que la calidad final la determina el objetivo.
- Soporte documentado para escenarios de tool calling agentico y depuracion multi-turno, presentes en el dataset de destilacion.
- Capacidad de razonamiento de tipo think sobre el objetivo, con destilacion especifica en regimen de razonamiento xhigh de seguridad y STEM.
- Dominio de codigo de sistemas: C++, CUDA, Python y Rust, segun las ventanas de codigo fuente del dataset de entrenamiento.
- Compatibilidad con decodificacion especulativa DFlash-2 y con precision NVFP4 en hardware Blackwell.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Aceleracion de inferencia de un modelo de 30B abliterated en GB10/DGX Spark: el drafter propone arboles de continuacion que el objetivo verifica de forma exacta, de modo que solo mejora el throughput (tok/s) sin alterar la distribucion de salida. Es el caso de uso principal.
- Generacion de codigo en produccion sobre modelos de 30B: al estar destilado con ventanas reales de C++, CUDA, Python y Rust, la aceptacion de borradores deberia ser mayor en prompts de codigo de sistemas que con un drafter stock; encaja en pipelines donde el objetivo genera parches sobre repositorios.
- Agentes de tool calling multi-turno: el dataset incluye rollouts agenticos con llamadas a herramientas, que es el regimen donde mas se agrava la deriva del drafter stock tras la edicion de pesos; util en orquestadores que encadenan decenas de pasos por sesion.
- Analisis de seguridad y red team: el modelo sirve para acelerar sesiones de evaluacion adversarial sobre el modelo OBLITERATED en modo razonamiento extendido, donde las secuencias son largas y el coste por token es alto.
- Investigacion de alineacion e interpretabilidad mecanicista: como la verificacion es sin perdida, permite comparar tasas de aceptacion del drafter antes y despues de la edicion de capas L8..L51 y cuantificar el efecto de la abliteration sobre las representaciones ocultas.
- Despliegue con memoria restringida: 1,84 GiB de pesos permiten mantener el drafter en VRAM junto a un objetivo cuantizado de 30B en una sola GPU consumer de gama alta o en un GB10, algo inviable con un drafter en BF16 de 5,54 GB.
- Reproduccion de experimentos de QAT especulativo: el repositorio ishtihoss/obliterated-dflash2-qat contiene el codigo de entrenamiento, exportador STE a NVFP4 y benchmark reproducible, util como base para destilar drafters de otros modelos abliterated.

## Benchmarks y rendimiento

La informacion disponible indica que los benchmarks se publican en el repositorio externo ishtihoss/obliterated-dflash2-qat, pero no se incluyen numeros concretos en la model card ni en los metadatos proporcionados.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: 1,84 GiB de pesos segun la model card (formato W4A16_NVFP4), mas overhead de codebooks BF16 de [202048, 256] y de activaciones; no se da una cifra total de VRAM en la informacion disponible.
- GPU recomendadas: NVIDIA Blackwell, en concreto sm_121a (GB10 / DGX Spark) y sm_120a. Los kernels NVFP4 estan asociados a estas arquitecturas.
- GPU consumer: no disponible; no se indica compatibilidad con RTX 4090 u otras arquitecturas no Blackwell.
- Opciones de despliegue: no disponible. La model card solo menciona el entorno de entrenamiento en 1x GB10 y los formatos safetensors; no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card describe el efecto esperado (mayor aceptacion de borradores y por tanto mas tok/s frente al drafter stock), pero sin cifras.

## Comparativa con modelos similares

| Modelo | Rol | Precision | Tamano | Contexto | Licencia | Compatibilidad |
|---|---|---|---|---|---|---|
| porkr/Muse-Glimmer-1.5-30B-OBLITERATED-NVFP4-assistant | Drafter DFlash-2 alineado a OBLITERATED | W4A16_NVFP4 | 1,84 GiB | No disponible | Apache 2.0 | Blackwell sm_121a / sm_120a |
| meta-models/Muse-Glimmer-1.5-30B-assistant | Drafter base stock | BF16 | 5,54 GB | No disponible | No disponible | Generico; no alineado a OBLITERATED |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED | Modelo objetivo verificado | Bloque-128 FP8 / BF16 | No disponible | No disponible | No disponible | Acompanante del drafter en este flujo |

No se identifican en la informacion proporcionada otros drafters especulativos comparables de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion y de contenido sensible: el modelo objetivo ha visto reducidas sus conductas de rechazo; la model card lo declara estrictamente para investigacion en seguridad de la IA, alineacion, red team e interpretabilidad mecanicista.
- Restricciones de uso: licencia Apache 2.0 con obligacion de conservar NOTICE y USAGE_POLICY.md y la atribucion a OBLITERATUS (Pliny the Liberator y LYSIOS) y a Meta Platforms, Inc.
- Dependencia de hardware: el formato NVFP4 y los kernels asociados apuntan a Blackwell (sm_121a / sm_120a); no hay datos de ejecucion en generaciones anteriores.
- El drafter no sirve como modelo generativo aislado: cualquier salida debe verificarse con el objetivo OBLITERATUS, de modo que no puede evaluarse fuera de esa pareja.
- Idiomas, longitud de contexto y parametros totales no estan documentados en la ficha del repo.
- Reputacion del artefacto: el repo tiene 0 descargas y 0 likes, creado y actualizado el 2026-12-28, sin evidencia publica de validacion independiente.
- La cuantizacion a 4 bits introduce ruido de redondeo de bin E2M1 que degrada la aceptacion de borradores; la verificacion sin perdida garantiza la calidad de la salida, pero no la velocidad.
- Advertencia sobre el recuento de parametros: los metadatos del repo no lo verifican; no deben derivarse de el estimaciones de VRAM ni de tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/porkr/Muse-Glimmer-1.5-30B-OBLITERATED-NVFP4-assistant
- Modelo base (objetivo): https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Checkpoint base del drafter: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio de entrenamiento, exportador NVFP4 y benchmarks: https://github.com/ishtihoss/obliterated-dflash2-qat
- Perfil de LYSIOS: https://lysios.ai
- Perfil de Pliny the Liberator en GitHub: https://github.com/elder-plinius
- Perfil de Pliny the Liberator en X: https://x.com/elder_plinius
- Perfil de LYSIOS en X: https://x.com/LYSIOS
