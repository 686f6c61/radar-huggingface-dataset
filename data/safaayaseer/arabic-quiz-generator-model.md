# SafaaYaseer/Arabic-Quiz-Generator-Model

## Resumen

Arabic-Quiz-Generator-Model es un sistema de generación automática de cuestionarios a partir de texto árabe, desarrollado por Safaa Yaseer en el marco del equipo Arabic-Quiz-Team. No es un transformer de propósito general ni un modelo cargable con `AutoModel`: es un ensemble de redes recurrentes y convolucionales implementado en PyTorch que combina un GRU con mecanismo de atención y copia (copy mechanism) para formular preguntas, y una CNN que actúa como selector de la respuesta candidata dentro del texto fuente.

El modelo genera tres formatos de pregunta —opción múltiple, respuesta corta y verdadero/falso— y está entrenado sobre el dataset SakinaSaif/Arabic-Quiz-Generator-Dataset, compuesto mayoritariamente por ARQGData más 600 ejemplos propios del equipo. Su relevancia radica en que cubre una tarea educativa específica en árabe con un pipeline ligero (GRU+CNN) y generación restringida por reglas, aunque con métricas de calidad bajas (Token F1 de 26,20 % en el conjunto de test completo) y sin licencia definida.

La ficha se basa únicamente en la información publicada en la model card; el repositorio de Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU con atención y copy mechanism + CNN selectora de respuesta (no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch: `base.pt`, `adapt.pt`, `span.pt`) |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | no disponible (pendiente de confirmar condiciones de ARQGData) |
| Formato de pesos | PyTorch `.pt` (`model/base.pt`, `model/adapt.pt`, `model/span.pt`) |

## Arquitectura y entrenamiento

El sistema consta de tres componentes: un GRU con atención y mecanismo de copia (`model/base.pt` y `model/adapt.pt`) que redacta la pregunta y puede copiar palabras poco frecuentes del texto fuente; una CNN (`model/span.pt`) que selecciona el span candidato a respuesta; y una capa de reglas (`quiz_safaa.py`) que ajusta el formato de la pregunta y de las opciones y realiza comprobaciones estructurales. La card advierte explícitamente que la salida mostrada en el ejemplo se apoya en la generación restringida (selector de respuesta más reglas), no en la generación libre del GRU.

El entrenamiento se realizó sobre 57.211 ejemplos de train, 7.123 de validación y 7.149 de test, sin solapamiento de párrafos ni preguntas entre particiones. La mayor parte proviene de ARQGData y 600 ejemplos son propios del equipo (480/60/60). La selección de checkpoints se hizo por mínima pérdida de validación: época 15 para el modelo base, época 2 para el ajuste con preguntas del equipo y época 3 para el selector de respuesta (CNN). No se indica en la información disponible si hubo RLHF, DPO u otra fase de alineación.

## Capacidades

- Generación de preguntas de opción múltiple a partir de un párrafo en árabe, con opciones y respuesta correcta.
- Generación de preguntas de respuesta corta y de tipo verdadero/falso.
- Selección de span candidato a respuesta mediante una CNN entrenada (2.707 contextos evaluados).
- Copia de palabras poco frecuentes del texto fuente gracias al mecanismo de copy.
- Aplicación de reglas de formato y filtrado estructural (`--format all`, `--level medium`).
- No soporta tool calling, agentes, visión ni audio (no disponible en la documentación).
- Capacidades multilingües limitadas al árabe.

## Casos de uso

- Generación de cuestionarios para docentes en árabe: dado un párrafo de un libro de texto, el pipeline devuelve ítems de opción múltiple, respuesta corta y verdadero/falso listos para revisión humana antes de usarse con estudiantes.
- Creación de material de autoevaluación con longitud controlada: el parámetro `--level` (p. ej. `medium`) ajusta la dificultad aproximada de los ítems, útil para generar baterías de repaso a partir de apuntes.
- Prototipado de herramientas educativas ETL (edtech): el conjunto de tres modelos `.pt` es ligero y no requiere GPUs de gama alta, lo que facilita integrarlo en backends de generación de quizzes.
- Investigación en generación de preguntas (QG) en árabe: sirve como línea base reproductible y comparable en métricas Token F1 y ROUGE-L sobre ARQGData.
- Generación de distractores y de pares verdadero/falso para bancos de preguntas: la salida estructurada permite cargarla luego en sistemas como Moodle o bancos tipo QTI tras filtrado.
- Auditoría lingüística de corpus pedagógicos: la etapa de reglas y el selector de span permiten extraer candidatos a respuesta y revisar si el texto fuente contiene información suficiente para formular preguntas válidas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Metrica | Subconjunto | N | Valor |
|---|---|---:|---:|
| Token F1 (antes del ajuste) | Test completo | 7.149 | 26,66 % |
| ROUGE-L (antes del ajuste) | Test completo | 7.149 | 25,92 % |
| Token F1 (tras el ajuste) | Test completo | 7.149 | 26,20 % |
| ROUGE-L (tras el ajuste) | Test completo | 7.149 | 25,48 % |
| Token F1 (antes del ajuste) | Preguntas del equipo | 60 | 12,02 % |
| ROUGE-L (antes del ajuste) | Preguntas del equipo | 60 | 11,16 % |
| Token F1 (tras el ajuste) | Preguntas del equipo | 60 | 19,74 % |
| ROUGE-L (tras el ajuste) | Preguntas del equipo | 60 | 18,70 % |
| Selector de respuesta: top-1 exacto | 2.707 contextos | — | 19,65 % |
| Selector de respuesta: top-5 | 2.707 contextos | — | 39,42 % |

Comparación con la versión CPU anterior del mismo proyecto:

| Metrica | CPU | GPU |
|---|---:|---:|
| Token F1, test completo | 25,50 % | 26,20 % |
| Token F1, preguntas del equipo | 20,11 % | 19,74 % |
| ROUGE-L, preguntas del equipo | 17,96 % | 18,70 % |

El autor señala que 60 de 60 muestras restringidas pasaron el control estructural (forma del ítem, no corrección de contenido) y que la comparación CPU/GPU es exploratoria, sin conjunto de validación independiente tras la elección de versión.

## Requisitos de hardware

- VRAM estimada: no disponible; los tres checkpoints son ficheros PyTorch `.pt` de tamaño no indicado, y la arquitectura GRU+CNN sugiere requisitos moderados de memoria.
- GPU recomendadas: no disponible; el autor publica una versión "GPU" del pipeline sin detallar el equipo usado.
- GPU de consumo: no hay datos de compatibilidad explícitos, aunque la arquitectura (GRU + CNN, sin attention cuadrática en transformer) indica que cabe en tarjetas de gama media/consumo con holgura (estimación no verificada).
- Opciones de despliegue: no vía vLLM, TGI ni Ollama (no es un transformer compatible con `AutoModel`); el despliegue es mediante scripts propios: `pip install -r requirements.txt` y `python quiz_safaa.py --text "..." --format all --level medium`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arabic-Quiz-Generator-Model (GPU) | GRU+atención+copy + CNN, PyTorch | no disponible | no disponible | no disponible | HF repo (0 descargas al consultar) |
| Versión CPU del mismo proyecto | GRU+atención+copy + CNN | no disponible | no disponible | no disponible | citada en la card del autor |
| Modelos transformer de QG en árabe (en general) | Transformer | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables de generación de preguntas en árabe con las mismas métricas; los datos de esta sección se limitan a lo publicado por el autor.

## Limitaciones y advertencias

- Métricas bajas de calidad: Token F1 de 26,20 % y ROUGE-L de 25,48 % en el test completo; el selector de respuesta acierta en top-1 solo el 19,65 % de los contextos.
- La generación libre del GRU puede producir formulaciones pobres o incorrectas; la calidad del ejemplo mostrado depende del pipeline restringido con reglas y selector CNN.
- El ajuste con ejemplos del equipo mejora el subconjunto propio (+7,72 puntos de Token F1) pero empeora ligeramente el test completo (−0,46 puntos), lo que apunta a sobreajuste a los 480 ejemplos propios de entrenamiento.
- Requiere párrafos ricos en información; con textos muy cortos el sistema pide un texto más rico en lugar de generar preguntas. El nivel de dificultad (`--level`) es aproximado.
- Riesgo de alucinación: el copy mechanism reduce la invención de palabras pero no garantiza corrección factual del ítem; el autor recomienda revisar cada pregunta antes de usarla con estudiantes.
- Restricción de licencia: la licencia no está definida porque las condiciones de uso de ARQGData no se han confirmado; la publicación es con fines educativos y exige contactar con el equipo antes de reutilizar.
- Monolingüe en árabe; no disponible para otros idiomas.
- 0 descargas y 0 likes en el repositorio en el momento de la consulta, sin evidencia de adopción externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SafaaYaseer/Arabic-Quiz-Generator-Model
- Dataset: https://huggingface.co/datasets/SakinaSaif/Arabic-Quiz-Generator-Dataset
- Organización del equipo: https://huggingface.co/Arabic-Quiz-Team
