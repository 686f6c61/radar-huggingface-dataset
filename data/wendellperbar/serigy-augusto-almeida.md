# wendellperbar/serigy-augusto-almeida

## Resumen

Serigy Augusto Almeida es un modelo de clasificación de imágenes especializado en morfología de galaxias, desarrollado por el usuario wendellperbar dentro del ecosistema Serigy. Se trata de un ajuste fino (finetune) del codificador visual SigLIP so400m-patch14-384 de Google, orientado a responder preguntas tipadas sobre recortes (cutouts) de galaxias del proyecto Galaxy Zoo DECaLS. El modelo no genera texto libre: emite decisiones estructuradas con probabilidades calibradas e incertidumbre asociada.

La propuesta técnica es la "predicción selectiva" con decisiones tipadas: el modelo responde preguntas booleanas (verdadero/falso con probabilidad), de elección (una opción de una lista) y de índice (nivel en un espectro ordenado). Al recibir la pregunta como texto, acepta paráfrasis y listas de opciones no vistas durante el entrenamiento. Esta flexibilidad lo distingue de un clasificador de clases fijas convencional.

Es relevante como prototipo de investigación para la astronomía asistida por IA, donde la calibración de la confianza y la capacidad de abstenerse son tan importantes como la precisión. El modelo es pequeño (~26 MB de pesos entrenados), se distribuye bajo licencia MIT y depende del SDK Serigy para la inferencia. No ha sido validado fuera de Galaxy Zoo DECaLS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual SigLIP so400m-patch14-384 con cabezas de decisión tipadas (finetune) |
| Parametros totales | no disponible (pesos entrenados ~26 MB; el backbone SigLIP so400m no se redistribuye) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen y pregunta en texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (5 ficheros `membro_{0..4}.safetensors` + JSON) |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip-so400m-patch14-384`, un codificador visión-lenguaje con parches de 14x14 píxeles a resolución 384. Sobre esta base se añaden cinco "miembros" (`membro_0` a `membro_4`), cada uno de aproximadamente 5 MB, que implementan las cabezas de decisión para las preguntas tipadas. La pregunta se introduce como texto, lo que permite reformulaciones y listas de opciones abiertas. El `config.json` documenta los modelos base con revisiones fijadas, la calibración, los priores de decisión, las preguntas de entrenamiento y las métricas de test.

El entrenamiento se realizó sobre el dataset `mrJordi0/galaxy-zoo-dataset`, derivado de Galaxy Zoo DECaLS, con etiquetas de morfología galáctica. El modelo incorpora calibración de confianza y un mecanismo de decisión balanceada (argmax de P dividido por el prior) para la selección de opciones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacable es el contrato "System One": salida JSON estructurada con respuestas, probabilidades e incertidumbre, diseñada para predicción selectiva.

## Capacidades

- Clasificación de morfología de galaxias mediante preguntas tipadas sobre recortes de imagen.
- Preguntas booleanas con probabilidad: `is_elliptical`, `is_spiral`, `is_merger`, `is_edge_on`, `is_galaxy`.
- Preguntas de elección: `grupo` (elíptica, espiral, irregular, merger), `subtipo_eliptica` (redonda, intermedia, charuto) y `subtipo_espiral` (de perfil, barrada, sin barra).
- Preguntas de índice: `how_rounded` (nivel en un espectro ordenado de redonda a charuto).
- Aceptación de paráfrasis y listas de opciones no presentes en el entrenamiento, al recibir la pregunta como texto.
- Salida con probabilidades calibradas e `uncertainty` para predicción selectiva.
- Decisión balanceada por prior (argmax de P / prior) para corregir desequilibrios de clase.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre.
- Capacidad monolingüe: solo inglés.

## Casos de uso

- Clasificación morfológica asistida en catálogos astronómicos: el modelo procesa recortes de Galaxy Zoo DECaLS y devuelve etiquetas tipadas con probabilidad, útil para preclasificar grandes lotes antes de la revisión humana.
- Filtrado con abstención en pipelines de ciencia ciudadana: gracias a la `uncertainty` y a la predicción selectiva, se pueden derivar a revisión humana únicamente los objetos con baja confianza, optimizando el esfuerzo de los voluntarios.
- Control de calidad de etiquetas existentes: comparar las respuestas del modelo con las etiquetas de Galaxy Zoo para detectar posibles errores o casos ambiguos en el catálogo.
- Búsqueda de mergers candidatos: la pregunta `is_merger` con probabilidad calibrada permite priorizar galaxias en interacción para estudios de evolución galáctica.
- Selección de muestras por subtipo: las preguntas `subtipo_eliptica` y `subtipo_espiral` permiten construir submuestras estratificadas (barradas, de perfil, charuto) para análisis morfológico comparativo.
- Prototipado de interfaces de pregunta-respuesta en astronomía: el contrato System One y la aceptación de paráfrasis facilitan integrar el modelo en herramientas donde el usuario formula preguntas en lenguaje natural sobre una imagen.
- Docencia y divulgación: el notebook quickstart y los ejemplos incluidos permiten demostrar clasificación morfológica interactiva en talleres, de forma análoga al trabajo divulgativo del profesor homenajeado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de test en `config.json` (placar, calibración y acierto por cobertura), pero no se proporcionan valores numéricos en la información accesible.

## Requisitos de hardware

- VRAM estimada: los pesos entrenados ocupan ~26 MB; el backbone SigLIP so400m (~400M parámetros) debe cargarse adicionalmente, lo que sitúa el requisito típico en torno a 2-4 GB en FP16, aunque no se documenta oficialmente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el SDK declara selección automática de dispositivo CUDA, MPS o CPU.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, así como en Apple Silicon vía MPS.
- Opciones de despliegue: SDK `serigy[vision]>=0.5` con `transformers>=5.18` y Python ≥ 3.14; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el repositorio no contiene código de inferencia propio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Serigy Augusto Almeida | Clasificador visual con preguntas tipadas (finetune SigLIP) | ~400M (backbone) + cabezas | no aplica | MIT | Hugging Face |
| google/siglip-so400m-patch14-384 | Codificador visión-lenguaje base | ~400M | no aplica | Apache 2.0 (según repositorio original) | Hugging Face |
| Clasificadores Galaxy Zoo DECaLS (CNN supervisadas) | Clasificación de clases fijas | variable | no aplica | variable | no disponible |

La comparación directa con otros clasificadores de morfología galáctica no está disponible en la información proporcionada. Frente al SigLIP base, la diferencia clave es la interfaz de preguntas tipadas con calibración y abstención, no un mayor tamaño.

## Limitaciones y advertencias

- Modelo de investigación/prototipo: no validado en otros levantamientos, resoluciones o bandas distintas de Galaxy Zoo DECaLS.
- Riesgo de alucinación: al aceptar preguntas y listas de opciones abiertas, puede producir respuestas plausibles pero incorrectas fuera de su dominio de entrenamiento.
- Sesgos: hereda los sesgos del dataset Galaxy Zoo DECaLS y del backbone SigLIP; no se documentan análisis de sesgo específicos.
- Limitación de idioma: solo inglés; las preguntas en otros idiomas no están soportadas oficialmente.
- Dependencia del SDK Serigy: el repositorio no incluye código de inferencia; requiere `serigy[vision]>=0.5`, `transformers>=5.18` y Python ≥ 3.14.
- Los modelos base (SigLIP y EmbeddingGemma 2) no se redistribuyen; deben descargarse de sus repositorios originales con revisiones fijadas.
- Licencia MIT para los pesos entrenados, pero conviene verificar las licencias de los modelos base antes de uso comercial.
- No apto para generación de texto, razonamiento general, tool calling ni tareas fuera de la clasificación morfológica de galaxias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wendellperbar/serigy-augusto-almeida
- Modelo base SigLIP: https://huggingface.co/google/siglip-so400m-patch14-384
- Modelo base EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- Dataset Galaxy Zoo: https://huggingface.co/datasets/mrJordi0/galaxy-zoo-dataset
- Paper referenciado (arXiv:2110.01024): https://arxiv.org/abs/2110.01024
- Fuente sobre la SEASE: https://memoriasdaastronomiaemsergipe.wordpress.com/2019/08/25/sobre-a-sease/
- Noticia sobre el profesor Augusto Almeida: https://g1.globo.com/se/sergipe/noticia/2026/08/21/morre-professor-augusto-almeida-em-aracaju.ghtml
