# tysirai/VGG-BiLSTM-CTC-STR

## Resumen

VGG-BiLSTM-CTC-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) desarrollado por el usuario tysirai. Resuelve la tarea de convertir una imagen que contiene texto en su transcripcion de caracteres, un paso fundamental en pipelines de OCR modernos. El modelo combina un extractor de caracteristicas convolucional de tipo VGG con una capa recurrente bidireccional (BiLSTM) y una cabeza de decodificacion CTC (Connectionist Temporal Classification), una arquitectura clasica y bien establecida para reconocimiento de secuencias sin segmentacion explicita.

Con 8.453.669 parametros, es un modelo compacto pensado para inferencia eficiente en entornos con recursos limitados. Se ha entrenado sobre los datasets sinteticos MJSynth y SynthText, lo que le permite generalizar a una amplia variedad de tipografias y estilos sin depender de anotaciones manuales a nivel de caracter. Su licencia Apache-2.0 facilita su integracion tanto en proyectos de investigacion como comerciales.

El modelo se publica bajo la libreria `tysirai` y el pipeline `image-to-text`, con pesos en formato safetensors. Es relevante para desarrolladores que necesitan un componente de reconocimiento de texto ligero, desplegable en CPU o GPU de consumo, dentro de sistemas de digitalizacion documental, lectura de matriculas, carteles o capturas de pantalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN VGG + BiLSTM + CTC (reconocimiento de texto en escena) |
| Parametros totales | 8.453.669 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; secuencia de salida variable segun CTC) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el paradigma clasico de STR: una red convolucional tipo VGG extrae un mapa de caracteristicas de la imagen de entrada, que se reduce a lo largo del eje vertical para producir una secuencia de vectores por columna. Sobre esa secuencia se aplica una BiLSTM que modela el contexto en ambas direcciones, y finalmente una capa lineal con decodificacion CTC que alinea la salida con la transcripcion sin necesidad de segmentacion caracter a caracter. Este diseno es robusto para longitudes variables y evita el coste de anotaciones a nivel de caracter.

El entrenamiento se realizo sobre MJSynth y SynthText, dos corpus sinteticos de referencia en la literatura de STR que cubren millones de imagenes de texto generadas con multiples fuentes, colores, fondos y transformaciones geometricas. La model card no detalla el numero exacto de tokens ni si se aplicaron tecnicas de aumento adicionales, ajuste fino supervisado o decodificacion con modelo de lenguaje. No se dispone de informacion sobre RLHF, DPO ni innovaciones como decodificacion especulativa o atencion lineal, ya que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto en escena (image-to-text): transcribe palabras contenidas en imagenes recortadas.
- Manejo de texto con transformaciones geometricas moderadas, gracias al entrenamiento con datos sinteticos.
- Salida de secuencia de longitud variable mediante decodificacion CTC.
- Funciona como componente de un pipeline OCR mayor (deteccion de texto + reconocimiento).
- Inferencia ligera: 8,45 M de parametros permiten ejecucion en CPU y GPU de consumo.
- No dispone de soporte de tool calling, function calling ni razonamiento multi-paso.
- No es un modelo multilingue ni generativo: su salida se limita a la transcripcion de la imagen.
- No dispone de modo thinking, vision general, audio ni capacidades de agente.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo reconoce lineas o palabras recortadas previamente por un detector, permitiendo reconstruir el texto de facturas, formularios o libros con un coste computacional minimo.
- Lectura de matriculas y senalizacion en imagenes: integrado tras un detector de regiones, transcribe caracteres alfanumericos en fotografias de vehiculos o carteles, adecuado por su tamano reducido para despliegue en dispositivos edge.
- Extraccion de texto en capturas de pantalla y aplicaciones: util para herramientas de accesibilidad o automatizacion que necesitan leer la interfaz de usuario a partir de imagenes.
- Preprocesado en pipelines de analitica documental: como etapa de reconocimiento dentro de un sistema RPA que procesa lotes de imagenes y alimenta bases de datos con el texto extraido.
- Reconocimiento en imagenes de escenas naturales controladas: para proyectos de investigacion que comparan arquitecturas STR clasicas frente a modelos basados en transformers, sirviendo como linea base ligera.
- Prototipado rapido y educacion: su licencia Apache-2.0 y su reducido tamano lo hacen idoneo para ensenar el funcionamiento de CTC y BiLSTM en cursos de vision por computador, o para validar ideas antes de escalar a modelos mayores.
- Sistemas de lectura de texto en tiempo real en CPU: al requerir pocos recursos, puede ejecutarse en servidores sin GPU para tareas de reconocimiento de bajo volumen.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente) sobre el banco TysirAI STR 2026.6:

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 83,40 | 94,17 |
| SVT | 81,45 | 93,09 |
| IC03 | 88,92 | 94,34 |
| IC13 | 85,21 | 93,34 |
| IC15 | 63,22 | 83,58 |
| SVTP | 69,77 | 88,35 |
| CUTE80 | 64,93 | 82,94 |
| SVHN | 61,07 | 62,18 |
| COCO-Text-V2 (valid) | 52,83 | 70,40 |
| TextZoom | 78,81 | 89,82 |
| Union14M-L curve | 4,70 | 33,75 |
| Union14M-L multi-oriented | 0,51 | 8,97 |
| Union14M-L artistic | 26,67 | no disponible en el extracto |

Los resultados muestran un rendimiento solido en datasets de texto regular (IIIT5K, IC03, IC13) y una caida acusada en escenarios dificiles como texto curvo, multi-orientado o artistico, coherente con un modelo entrenado principalmente con datos sinteticos y sin mecanismos de rectificacion geometrica.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 dado el tamano del modelo (8,45 M de parametros, aproximadamente 34 MB de pesos). En la practica, el consumo vendra dominado por el framework y el tamano del lote.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una GTX 1650, RTX 3050 o superior ofrece margen de sobra.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: al usar la libreria `tysirai` y pesos safetensors, el despliegue dependera del codigo del autor. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje y no a este tipo de red.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGG-BiLSTM-CTC-STR (este) | 8,45 M | VGG + BiLSTM + CTC | Imagen de palabra | Apache-2.0 | Hugging Face |
| CRNN (Shi et al., 2015) | ~8-9 M | CNN + BiLSTM + CTC | Imagen de palabra | Codigo abierto (referencia) | Multiples implementaciones |
| Rosetta (Facebook, 2018) | no disponible | ResNet + CTC | Imagen de palabra | Codigo abierto | Repositorio de investigacion |
| PARSeq (2022) | ~24 M | Transformer encoder-decoder | Imagen de palabra | Apache-2.0 | Hugging Face / GitHub |

La comparativa se basa en arquitecturas de referencia de la literatura; no se dispone de resultados homogeneos de todos ellos en los mismos datasets dentro de la informacion proporcionada. Este modelo se posiciona como una implementacion ligera y de licencia permisiva, en la linea de CRNN, con menor capacidad que enfoques transformer como PARSeq en escenarios dificiles.

## Limitaciones y advertencias

- Entrenado solo con datos sinteticos (MJSynth, SynthText): puede degradarse en texto real con ruido, baja resolucion, curvas pronunciadas u orientaciones no vistas, como reflejan los resultados en Union14M-L.
- Rendimiento bajo en texto curvo (4,70 % de word accuracy) y multi-orientado (0,51 %), por lo que no es adecuado para escenas naturales sin preprocesado de rectificacion.
- No se especifican los idiomas soportados; probablemente limitado a caracteres alfanumericos latinos, pero no esta confirmado.
- Riesgo de alucinacion de caracteres: CTC puede producir transcripciones plausibles pero incorrectas en imagenes ambiguas o de baja calidad.
- No hay informacion sobre sesgos en los datos de entrenamiento sinteticos.
- La licencia Apache-2.0 permite uso comercial, pero la model card indica que la licencia de los datos de entrenamiento es desconocida (`training_data: unknown`), lo que conviene revisar antes de un despliegue comercial.
- Resultados de benchmarks no verificados de forma independiente (`verified: false`).
- La libreria `tysirai` es especifica del autor; la integracion requerira revisar el codigo de ejemplo o el repositorio asociado.
- No dispone de documentacion sobre cuantizacion ni formatos alternativos de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/VGG-BiLSTM-CTC-STR
- Resultados del banco STR (TysirAI STR 2026.6): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia CTC (Graves et al.): https://arxiv.org/abs/1904.01906 (referenciado en los tags del modelo)
- Dataset MJSynth: https://www.robots.ox.ac.uk/~vgg/data/text/
- Dataset SynthText: https://www.robots.ox.ac.uk/~vgg/data/scenetext/
