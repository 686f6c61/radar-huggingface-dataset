# tysirai/PBBN-BiLSTM-MJST-STR

## Resumen

PBBN-BiLSTM-MJST-STR es un modelo de reconocimiento de texto en escenas (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face bajo el pipeline `image-to-text`. Con 5.023.589 parametros, es un modelo compacto disenado para transcribir palabras y cadenas de texto contenidas en imagenes naturales, una tarea clasica en vision por computador con aplicaciones directas en digitalizacion documental, lectura de matricula, carteleria y automatizacion de procesos.

El modelo se presenta como un artefacto alojado (`hosted`) dentro de la libreria propietaria `tysirai` y se evalua de forma sistematica en el leaderboard interno TysirAI STR board, con resultados declarados sobre diez conjuntos de test estandar del ambito (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2 y TextZoom), ademas de los benchmarks de Union14M-L. Su relevancia actual radica en que ofrece un punto de partida ligero y de licencia permisiva (Apache-2.0) para tareas de OCR de palabras sueltas, aunque con un rendimiento muy desigual segun el tipo de escena.

La nomenclatura del modelo sugiere una arquitectura PBBN (probablemente un backbone de normalizacion tipo pyramid o similar) combinada con una capa recurrente BiLSTM y entrenamiento sobre los datasets sinteticos MJSynth y SynthText. No se dispone de documentacion tecnica detallada en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura sugiere PBBN + BiLSTM) |
| Parametros totales | 5.023.589 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento con restricciones (ver limitaciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no incluye una descripcion tecnica detallada de la arquitectura. El nombre del modelo, PBBN-BiLSTM-MJST-STR, apunta a una combinacion de un modulo de normalizacion o backbone (PBBN) con una red recurrente bidireccional BiLSTM, un patron habitual en reconocedores de texto en escena de tipo CRNN. El sufijo MJST probablemente hace referencia a los datasets sinteticos MJSynth y SynthText, que aparecen declarados como `datasets` en la model card.

El entrenamiento se realizo sobre `tysirai/MJSynth-STR` y `tysirai/SynthText-STR`, versiones adaptadas de los conocidos conjuntos sinteticos de texto. No se especifican el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste fino, aumento de datos o entrenamiento adversarial. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El modelo se publica como artefacto `hosted` dentro de la libreria `tysirai`, lo que implica que su carga y ejecucion dependen de esa libreria.

## Capacidades

- Reconocimiento de texto en imagenes (scene text recognition) a nivel de palabra o cadena corta.
- Salida en formato texto a partir de una imagen de entrada (pipeline `image-to-text`).
- Evaluado en conjuntos de test estandar de STR: IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2 y TextZoom.
- Evaluado tambien en subconjuntos de Union14M-L (curve, multi-oriented, artistic), aunque con resultados muy bajos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documenta capacidad multilingue; los idiomas soportados figuran como no disponibles.
- No se documentan capacidades de vision general, audio ni generacion de texto libre.

## Casos de uso

- Digitalizacion de carteles y rotulos: el modelo puede transcribir palabras sueltas en fotografias de carteles, senales o etiquetas, aprovechando su entrenamiento sobre MJSynth y SynthText. Es adecuado para escenas relativamente limpias y texto horizontal.
- Lectura de matriculas y placas: con 5 millones de parametros y salida directa de texto, puede integrarse en pipelines embebidos de reconocimiento de placas en condiciones controladas, aunque su rendimiento en escenas complejas (IC15, SVTP) es limitado.
- Indexacion de imagenes en repositorios: para anadir metadatos textuales a grandes volumenes de imagenes, el modelo ofrece una inferencia ligera que puede ejecutarse en CPU o GPU de gama baja.
- Preprocesado para pipelines de OCR documental: como primera etapa de deteccion de palabras en recortes de documentos escaneados, antes de un OCR completo.
- Automatizacion de lectura de ticket y etiquetas: en recortes de texto impreso con buena calidad, el modelo alcanza precisiones superiores al 80% en word accuracy (IIIT5K, SVT, IC03), suficiente para tareas de verificacion asistida.
- Prototipado e investigacion en STR: al ser un modelo pequeno y con licencia Apache-2.0, sirve como baseline reproducible para comparar arquitecturas o tecnicas de aumento de datos en reconocimiento de texto.
- Filtrado de imagenes por contenido textual: para clasificar o etiquetar imagenes que contienen texto legible en escenas controladas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el leaderboard TysirAI STR board 2026.6 (run 4577c40cee457179). Ninguno de los resultados esta verificado (`verified: false`).

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 81,70 | 93,63 |
| SVT | test | 81,14 | 92,88 |
| IC03 | test | 88,92 | 94,23 |
| IC13 | test | 85,11 | 92,80 |
| IC15 | test | 61,24 | 82,38 |
| SVTP | test | 67,44 | 86,23 |
| CUTE80 | test | 59,38 | 80,10 |
| SVHN | test | 54,92 | 56,30 |
| COCO-Text-V2 | valid | 50,73 | 68,96 |
| TextZoom | test | 77,17 | 88,70 |
| Union14M-L curve | benchmark_curve | 3,13 | 26,48 |
| Union14M-L multi-oriented | benchmark_multi_oriented | 0,58 | 8,63 |

Los resultados muestran un rendimiento solido en conjuntos con texto horizontal y relativamente limpio (IC03, IC13, IIIT5K, SVT) y una caida pronunciada en escenas irregulares (IC15, SVTP, CUTE80) y especialmente en los subconjuntos de Union14M-L (curve, multi-oriented, artistic), donde la precision es marginal. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~5 millones de parametros, la huella en memoria es minima (del orden de decenas de MB en fp32 y menos en fp16). No se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo puede ejecutarse en CPU sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en dispositivos embebidos.
- Opciones de despliegue: no se documentan opciones estandar como vLLM, llama.cpp, Ollama o TGI. El modelo se distribuye como artefacto `hosted` de la libreria `tysirai`, por lo que el despliegue depende de esa libreria. Los pesos estan en formato safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de STR en la informacion proporcionada. Como referencia cualitativa, los reconocedores de texto en escena tipicos de la literatura (CRNN, ASTER, TRBA, PARSeq) manejan ordenes de magnitud similares de parametros (entre 5 y 50 millones) y se evaluan en los mismos conjuntos (IIIT5K, SVT, IC13, IC15, SVTP, CUTE80), pero no se han aportado resultados de esos modelos en esta ficha, por lo que no se incluye comparativa numerica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PBBN-BiLSTM-MJST-STR | 5.023.589 | no disponible | Apache-2.0 (pesos); datos con restricciones | Hugging Face (libreria tysirai) |
| Alternativas STR de la literatura | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en escenas irregulares: Union14M-L curve (3,13% word accuracy) y multi-oriented (0,58%) indican que el modelo no esta preparado para texto curvado, rotado o artistico.
- Caida notable en escenas naturales complejas: IC15 (61,24%), SVTP (67,44%) y CUTE80 (59,38%) estan muy por debajo de los resultados en conjuntos controlados.
- SVHN (54,92% word accuracy, 56,30% 1-NED) sugiere dificultades con digitos en escenas naturales.
- Riesgo de alucinacion en la transcripcion: como todo modelo generativo de texto a partir de imagen, puede producir cadenas plausibles pero incorrectas, especialmente en imagenes de baja calidad.
- Restricciones de licencia en datos de entrenamiento: aunque el codigo y los pesos son Apache-2.0, la model card indica que SynthText tiene "VGG Terms of Access, dataset group 2 (research, no commercial use)" y que la licencia de MJSynth es desconocida. Esto puede afectar al uso comercial del modelo entrenado con esos datos, por lo que conviene revisar la situacion legal antes de desplegarlo en produccion.
- Resultados no verificados: todos los benchmarks declarados tienen `verified: false`, por lo que deben tomarse como cifras del autor y no como resultados auditados.
- Dependencia de la libreria `tysirai`: el modelo es un artefacto `hosted` de una libreria propietaria, lo que puede limitar la portabilidad a frameworks estandar.
- Idiomas soportados no disponibles: no se especifica si el modelo maneja alfabetos no latinos o caracteres especiales.
- Sin documentacion tecnica detallada: no se describen la arquitectura exacta, el preprocesado de imagenes ni el decodificador, lo que dificulta la reproduccion.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/PBBN-BiLSTM-MJST-STR
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset de entrenamiento MJSynth-STR: https://huggingface.co/datasets/tysirai/MJSynth-STR
- Dataset de entrenamiento SynthText-STR: https://huggingface.co/datasets/tysirai/SynthText-STR
