# Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin-Tenstorrent-Tensix

## Resumen

Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin-Tenstorrent-Tensix es una cuantizacion en formato BFP (block floating point) de `tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin`, un modelo de vision-lenguaje-accion (VLA) para robotica bimanual. La publica la organizacion Xylolabs como proyecto comunitario independiente, no vinculado a Tencent ni a Tenstorrent, y ofrece los pesos empaquetados en tiles para la arquitectura Tensix de Tenstorrent en dos precisiones: `bfp8-packed/` (bfloat8_b) y `bfp4-packed/` (bfloat4_b).

El modelo base es el nucleo PerAction de Hy-Embodied-Apexio-1.0, un Mixture-of-Transformers de 3,26B de parametros (anchura 1664, 28 capas, 26 cabezas) con expertos de percepcion, accion y prediccion, acoplado a Cognition-Sys1, un VLM MoT HY-Embodied-0.5 de 4B totales y 2,2B activos. Esta version concreta es el fine-tune sobre RoboTwin 2.0 (aloha-agilex, 50 tareas) en espacio articular bimanual.

Su relevancia radica en que permite ejecutar un modelo VLA de robotica sobre aceleradores Tenstorrent con pesos ya convertidos al formato nativo Tensix: 845 matrices lineales quedan empaquetadas en tiles bfp8 o bfp4, mientras que embeddings, MLPs de vision de anchura 4304, proyecciones de accion, normas y estadisticas de normalizacion se mantienen en BF16. El repo ocupa 12,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction core) + Cognition-Sys1 VLM MoT |
| Parametros totales | 3,26B en PerAction; Cognition-Sys1 de 4B totales (2,2B activos) |
| Parametros activos | 2,2B (Cognition-Sys1); PerAction no es MoE denso en el sentido habitual |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8-packed (bfloat8_b) y bfp4-packed (bfloat4_b, ~4,5 bits) sobre 845 matrices lineales en tiles Tensix |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con LICENSE_Tencent_HY) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (bfp8-packed y bfp4-packed) |
| Pipeline | robotics |
| Libreria | transformers |
| Tamano del repo | 12,8 GB |
| Modelo base | tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin (revision efcbc5d08236) |
| Fine-tune | RoboTwin 2.0, aloha-agilex, 50 tareas, espacio articular bimanual |

## Arquitectura y entrenamiento

El nucleo PerAction es un Mixture-of-Transformers de anchura 1664 y profundidad 28 con 26 cabezas de atencion, estructurado en tres tipos de expertos: percepcion, accion y prediccion. Suma 3,26B de parametros y se apoya en Cognition-Sys1, un VLM Mixture-of-Transformers (HY-Embodied-0.5) de 4B totales y 2,2B activos con 32 tokens de registro; los tokens de objetivo se cachean por subobjetivo para evitar recalcularlos en cada paso de control.

El checkpoint base fue post-entrenado sobre 50 tareas de RoboTwin 2.0 con el manipulador bimanual aloha-agilex, y esta publicacion es una cuantizacion posterior del autor comunitario. La conversion empaqueta en tiles Tensix las 845 matrices lineales de ambos subsistemas (Cognition-Sys1 y PerAction-M), dejando en BF16 las capas sensibles: embeddings, MLPs de AdaLN y temporales, MLPs de vision de anchura 4304, proyecciones de entrada/salida de accion, normas y estadisticas de normalizacion.

La empaquetadura bfp8 usa el redondeo exacto `bfloat8_b` de TT-NN; la bfp4 emplea busqueda de exponente compartido por bloque con `EXP_OFFSETS=(0, -1)`. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas en espacio articular bimanual para 50 tareas de RoboTwin 2.0.
- Percepcion visual y comprension de instrucciones en lenguaje natural mediante Cognition-Sys1 (VLM tipo MoT).
- Razonamiento multi-paso por subobjetivos: los tokens de objetivo se cachean por subobjetivo y los expertos de prediccion modelan el estado futuro.
- Control de latencia de accion: el tier `m` reporta 28,1 ms por accion en el modelo base de referencia.
- Despliegue en hardware Tenstorrent Tensix con pesos preempaquetados en bfp8 y bfp4.
- Soporte de tool calling, agentes conversacionales, vision generalista, audio o modo thinking: no disponibles en la informacion proporcionada (el pipeline es exclusivamente `robotics`).

## Casos de uso

- Manipulacion bimanual en simulacion RoboTwin 2.0: evaluar politicas entrenadas sobre las 50 tareas del benchmark usando el checkpoint tal cual, gracias al fine-tune especifico en aloha-agilex.
- Prototipado en aceleradores Tenstorrent: desplegar el modelo en Wormhole o Blackhole en formato bfp8/b fp4 para medir rendimiento real en silicio sin pasar por la conversion a tensores Tensix.
- Conversion y verificacion de cuantizaciones: usar la herramienta `tensix-bfp-gptq` para verificar o desempaquetar a BF16, comparando las cifras de paridad publicadas (PCC media 0,999972 en bfp8 frente a 0,993867 en bfp4) con el checkpoint original.
- Investigacion en VLA con restricciones de memoria: la version bfp4 de 4,88 GB reduce el peso a menos de la mitad que la bfp8 de 7,90 GB, siendo adecuada para entornos con VRAM o memoria de NPU limitada.
- Evaluacion de expertos de percepcion, accion y prediccion: la estructura MoT permite aislar el comportamiento de cada tipo de experto y estudiar el efecto de la cuantizacion por subsistema (hay un DESGLOSE por subsistema en BENCHMARKS.md y quant_report.json).
- Integracion en pipelines de robotica con inferencia local: los 28,1 ms por accion del tier `m` (modelo base) permiten frecuencias de control del orden de decenas de hercios para bucle cerrado.

## Benchmarks y rendimiento

Los unicos datos cuantitativos disponibles son las metricas de paridad en espacio de pesos frente al checkpoint BF16, medidas en CPU con PyTorch 2.15.0 sobre las 845 matrices empaquetadas:

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo de pesos | PCC medio de pesos | Rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| bfp8-packed | 7,90 GB | 845 | 0,999959 | 0,999972 | 0,00754 |
| bfp4-packed | 4,88 GB | 845 | 0,991116 | 0,993867 | 0,11055 |

No se han publicado resultados de benchmarks de tareas (exito en RoboTwin, GSM8K, HumanEval, MMLU) en la informacion disponible. El DESGLOSE por subsistema y las comparativas RTN se enlazan en BENCHMARKS.md y quant_report.json del repo.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Tensix (Blackhole y Wormhole, segun las marcas citadas en el aviso legal). Los pesos estan empaquetados exclusivamente para este formato; para otras GPU se debe desempaquetar a BF16 con `tensix_bfp.packed unpack`.
- Tamano en memoria: 7,90 GB en bfp8 y 4,88 GB en bfp4 solo para las 845 matrices empaquetadas; hay que anadir las capas en BF16 (embeddings, MLPs de AdaLN, MLPs de vision de anchura 4304, proyecciones de accion, normas), mas activaciones. El repo completo pesa 12,8 GB.
- GPU recomendadas: no aplica para la inferencia nativa Tensix; para la verificacion o desempaquetado a BF16 en CPU no se requiere GPU. No se especifican GPUs A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: no disponible por la cuantizacion especifica; el modelo base en BF16 se aproxima a 7-8 GB solo en pesos, sin incluir el VLM de 4B, por lo que en consumer GPU seria ajustado.
- Opciones de despliegue: el pipeline es Tensix con el paquete `tensix-bfp-gptq` (`python -m tensix_bfp.packed verify` y `unpack`); existencia de soporte en vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: el tier `m` del modelo base reporta 28,1 ms por accion; no hay latencia publicada para esta version cuantizada en concreto.

## Comparativa con modelos similares

| Modelo | Parametros PerAction | Cognition-Sys1 | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin-Tensix (este) | 3,26B, 845 matrices en bfp8/bfp4 | HY-Embodied-0.5 (2,2B activos) | no disponible | Apache-2.0 | Tenstorrent Tensix |
| Hy-Embodied-Apexio-1.0-m-hy05 (base BF16) | 3,26B en BF16 | HY-Embodied-0.5 (2,2B activos) | no disponible | Apache-2.0 | GPU HPC / CUDA |
| Hy-Embodied-Apexio-1.0-s-hy05 | 1,46B (17,5 ms) | HY-Embodied-0.5 | no disponible | Apache-2.0 | GPU HPC / CUDA |
| Hy-Embodied-Apexio-1.0-nano-hy05 | 0,47B (7,8 ms) | HY-Embodied-0.5 | no disponible | Apache-2.0 | GPU HPC / CUDA |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | 1,46B (17,5 ms) | RynnBrain1.1-2B | no disponible | Apache-2.0 | GPU HPC / CUDA |

Los otros modelos de la familia son versiones BF16 sin cuantizar para Tensix; esta version es la unica de la serie que ofrece pesos empaquetados en bfp8/bfp4 para aceleradores Tenstorrent.

## Limitaciones y advertencias

- Los pesos son especificos del formato Tensix bfp8/bfp4: no se pueden cargar directamente en CUDA o en transformers sin desempaquetar a BF16 previamente.
- La cuantizacion bfp4 degrada la paridad de pesos significativamente (PCC medio 0,993867 y Rel-L2 medio 0,11055 frente a 0,999972 y 0,00754 en bfp8); la perdida de rendimiento en tareas de robotica no esta cuantificada.
- No hay datos de benchmarks de tarea para esta version cuantizada; el unico dato es la paridad en espacio de pesos.
- No se han publicado datos sobre sesgos, riesgos de alucinacion en trayectorias o fallos de manipulacion en produccion.
- El modelo esta especializado en RoboTwin 2.0 con el robot aloha-agilex; su transferencia a otros robots, tareas o entornos no esta documentada.
- Idiomas soportados y longitud de contexto: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 con terminos adicionales de Tencent (LICENSE_Tencent_HY): revisar NOTICE para la revision de origen y las modificaciones antes de uso comercial.
- Aviso legal del autor comunitario: Xylolabs no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin/tree/efcbc5d08236b7a7f205a67607323e32384b3490
- Paper: https://arxiv.org/abs/2612.13810
- Codigo: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Pagina del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Coleccion de la familia en Hugging Face: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Herramienta de cuantizacion Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variantes de la familia: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05, https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05, https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05, https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1, https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-umt5, https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-umt5
- Archivos de paridad citados en la model card: BENCHMARKS.md, quant_report.json, MANIFEST (dentro del repo)
