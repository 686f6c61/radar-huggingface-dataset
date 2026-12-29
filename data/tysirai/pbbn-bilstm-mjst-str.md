# tysirai/PBBN-BiLSTM-MJST-STR

## Resumen

PBBN-BiLSTM-MJST-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Convierte una imagen de una palabra o linea de texto en su transcripcion, dentro del pipeline `image-to-text` y la tarea `str/recognition`. El acronimo del identificador apunta a una arquitectura basada en una red PBBN y una capa recurrente BiLSTM, entrenada sobre los datasets sinteticos MJSynth y SynthText (de ahi las siglas MJST).

El modelo tiene 5.023.589 parametros, por lo que se trata de un modelo muy compacto, orientado a tareas de OCR especializado mas que a generacion de texto general. El autor proporciona resultados en doce conjuntos de evaluacion estandar de STR, con una exactitud a nivel de palabra que va del 88,92 % en IC03 al 0,58 % en el subconjunto `multi-oriented` de Union14M-L.

Su relevancia practica es que ofrece un punto de partida ligero y de licencia Apache-2.0 para integrar OCR de palabra en pipelines de vision por computador, con una huella de parametros que cabe en CPU y GPU de consumo. Conviene, no obstante, revisar el aviso sobre la licencia de SynthText antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PBBN + BiLSTM (red de reconocimiento de texto en escena; detalles internos no disponibles) |
| Parametros totales | 5.023.589 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica: entrada de imagen, salida de transcripcion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El identificador del modelo, `PBBN-BiLSTM-MJST-STR`, indica una red cuyo nucleo combina un modulo PBBN con una BiLSTM (bidirectional long short-term memory) para la decodificacion secuencial de caracteres. El autor no publica la model card con detalles de la arquitectura, por lo que no se dispone de informacion sobre el extractor de caracteristicas, el numero de capas de la BiLSTM, la cabecera de decodificacion ni si se emplea CTC o attention.

El entrenamiento se realizo sobre los datasets sinteticos **MJSynth** (`tysirai/MJSynth-STR`) y **SynthText** (`tysirai/SynthText-STR`), ambos referenciados en la model card. No se especifica el numero de tokens, el numero de imagenes, el esquema de optimizacion ni si hubo tecnicas de ajuste fino posteriores como RLHF o DPO (no aplicables habitualmente en una tarea supervisada de tipo OCR). La model card declara la licencia de MJSynth como desconocida y la de SynthText bajo los VGG Terms of Access, grupo 2, restringida a investigacion y sin uso comercial.

## Capacidades

- Reconocimiento de texto en escena (scene text recognition): transcripcion de palabras o lineas de texto contenidas en imagenes a texto.
- Salida a nivel de palabra, evaluada con exactitud de palabra y `1 - NED` (distancia normalizada de edicion).
- Compatibilidad con el pipeline `image-to-text` de Hugging Face.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas ni conversacion multiturno: es un modelo especifico de OCR.
- No se declara soporte de tool calling, function calling ni uso como agente.
- No se declara soporte multilingue ni lista de idiomas.
- No se declaran capacidades de vision general (deteccion de objetos, captioning) mas alla del reconocimiento de texto.
- Las etiquetas `hosted` y `tysirai` sugieren una integracion gestionada por el propio autor, aunque no se detalla en la informacion disponible.

## Casos de uso

- Digitalizacion de carteles y rotulos: el modelo permite convertir imagenes de rotulos comerciales, senales viarias o carteles publicitarios en texto plano, con 87,44 % de exactitud de palabra sobre SVT y 81,14 % sobre SVT en la comparativa de benchmark. Es adecuado por la baja huella de parametros (5 M) que permite procesar lotes grandes.
- Lectura de matriculas o codigos alfanumericos en fotografia controlada: con una exactitud de 81,14 % en SVT, puede emplearse en tareas de verificacion donde se tolere un porcentaje de fallo y se combine con re-lectura o revision humana.
- Extraccion de texto en documentos escaneados de alta calidad: sobre IC03 el modelo alcanza 88,92 % de word accuracy y 94,23 % en `1 - NED`, por lo que es util en pipelines de OCR de documentos con tipografia impresa limpia.
- Cumplimiento y auditoria de publicidad: extraer texto de imagenes publicitarias en bases de datos para deteccion de marcas, palabras prohibidas o etiquetado requiere un modelo ligero que pueda ejecutarse sobre millones de imagenes; esta es la funcion natural de este modelo.
- Filtrado previo en sistemas de reconocimiento de documentos: al ser tan pequeno cabe en CPU y en GPU de consumo, por lo que puede usarse como primera etapa de OCR rapida sobre recortes de palabras antes de modelos mas grandes.
- Aplicaciones de accesibilidad: transcripcion de texto en imagenes para lectores de pantalla o sistemas de asistencia en entornos con texto impreso (carteles, packaging) en los que la latencia y el coste por inferencia importan.
- Investigacion en STR: el modelo y sus resultados publicados para 12 benchmarks permiten servir como referencia reproducible para comparar arquitecturas o esquemas de aumento de datos en reconocimiento de texto en escena.

## Benchmarks y rendimiento

Los siguientes datos son los declarados por el autor en el `model-index` de la model card. Todos figuran como no verificados (`verified: false`).

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 81,70 % | 93,63 % |
| SVT | test | 81,14 % | 92,88 % |
| IC03 | test | 88,92 % | 94,23 % |
| IC13 | test | 85,11 % | 92,80 % |
| IC15 | test | 61,24 % | 82,38 % |
| SVTP | test | 67,44 % | 86,23 % |
| CUTE80 | test | 59,38 % | 80,10 % |
| SVHN | test | 54,92 % | 56,30 % |
| COCO-Text-V2 | valid | 50,73 % | 68,96 % |
| TextZoom | test | 77,17 % | 88,70 % |
| Union14M-L (curve) | benchmark_curve | 3,13 % | 26,48 % |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 0,58 % | 8,63 % |

Fuente: `TysirAI str board 2026.6, run 4577c40cee457179` (repositorio de resultados en Hugging Face Datasets).

No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparaison con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 5,02 millones de parametros, la huella de pesos en precision FP32 es de aproximadamente 20 MB y en FP16 de aproximadamente 10 MB, por lo que la memoria de activaciones dependera del tamano de las imagenes de entrada.
- GPU recomendadas: no disponible. Dado el tamano, cualquier GPU de consumo (por ejemplo, RTX 4090, RTX 3060) deberia poder ejecutar el modelo con holgura, aunque no hay datos publicados de latencia.
- Cabida en GPU de consumo: previsiblemente si, en cualquier GPU con al menos unos cientos de MB libres de VRAM, si bien no hay confirmacion publicada.
- Opciones de despliegue: no se documentan en la model card. Al usar la libreria `tysirai` y formato safetensors, el despliegue requerira la libreria del autor; no hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI (no recomendados, por tratarse de un modelo de vision especializado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta restringido a reconocimiento de texto por palabra; no realiza generacion de lenguaje ni razonamiento.
- El rendimiento cae drasticamente en texto curvo (3,13 % de exactitud en `curve`) y en texto multi-orientado (0,58 % en `multi-oriented`), por lo que no debe emplearse directamente en escenas con esas deformaciones.
- La exactitud a nivel de palabra sobre texto en escena no controlado (IC15: 61,24 %; SVTP: 67,44 %; CUTE80: 59,38 %; SVHN: 54,92 %; COCO-Text-V2: 50,73 %) es baja para aplicaciones criticas y recomienda revision humana o post-procesado.
- La licencia de los datos de entrenamiento no esta limpia para uso comercial: MJSynth aparece con licencia desconocida y SynthText bajo los VGG Terms of Access, grupo 2, con restriccion a investigacion y sin uso comercial. Aunque los pesos y el codigo se publican como Apache-2.0, el uso comercial del modelo entrenado con esos datos puede estar sujeto a restricciones adicionales.
- No se especifican soluciones a problemas de sesgo o alucinacion del reconocedor; como OCR determinista, el riesgo de alucinacion se materializa en transcripciones erroneas, no en contenido inventado a nivel semantico.
- No se declaran idiomas soportados; se desconoce si el modelo maneja alfabetos distintos del latino o signos diacriticos.
- Los resultados de benchmark estan declarados por el autor y marcados como no verificados (`verified: false`).
- La informacion sobre arquitectura, cuantizacion y despliegue es limitada: la model card no detalla la capa PBBN ni el esquema de decodificacion.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/PBBN-BiLSTM-MJST-STR
- Dataset MJSynth-STR: https://huggingface.co/datasets/tysirai/MJSynth-STR
- Dataset SynthText-STR: https://huggingface.co/datasets/tysirai/SynthText-STR
- Resultados de leaderboard: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
