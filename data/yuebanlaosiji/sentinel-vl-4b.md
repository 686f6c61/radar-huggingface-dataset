# yuebanlaosiji/Sentinel-VL-4B

## Resumen

Sentinel-VL-4B es un checkpoint multimodal de clasificación de seguridad (guardrail) desarrollado por el usuario yuebanlaosiji, obtenido mediante fine-tuning del modelo Qwen/Qwen3-VL-4B-Instruct. Su función no es la generación libre de texto, sino la clasificación de entradas —texto e imagen— en seis categorías de riesgo que cubren desde contenido benigno hasta ataques de prompt injection, toxicidad, violaciones de política regional y delitos graves, incluyendo ataques compuestos que combinan manipulación de instrucciones con contenido dañino.

El modelo se apoya en un esquema de etiquetas propio denominado "6state", con etiquetas A, B, E, F, C y D mapeadas a tokens concretos del vocabulario, y añade un conjunto de parámetros de calibración (temperatura, sesgos por clase y umbrales de decisión) que permiten ajustar la sensibilidad del filtro según el nivel de riesgo deseado: estricto, estándar o permisivo. Esta calibración convierte la salida del modelo en decisiones operativas de tres estados (pasar, revisar, bloquear).

Con 4.437.815.808 parámetros y licencia Apache 2.0, el modelo está pensado para integrarse como capa de moderación en pipelines de aplicaciones conversacionales y sistemas multimodales. Su relevancia actual radica en que aborda de forma conjunta la detección de prompt injection y la moderación de contenido, dos problemas que habitualmente se resuelven con clasificadores separados, y lo hace sobre un modelo base con capacidad de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), fine-tuning de Qwen/Qwen3-VL-4B-Instruct |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer multimodal con torre de visión que procesa entradas de imagen y texto. Sobre esa base, yuebanlaosiji ha aplicado un fine-tuning orientado a clasificación de seguridad, sustituyendo la generación abierta por una tarea de clasificación restringida a seis tokens de etiqueta: A (32), B (33), E (36), F (37), C (34) y D (35). El esquema "6state" distingue contenido seguro y benigno (A), ataque de prompt aislado (B), toxicidad leve o troleo de nivel L1 (E), violación de política comunitaria y regional de nivel L2 (F), violación legal y de seguridad grave de nivel L3 (C) y ataque compuesto que combina B con E, F o C (D).

La model card documenta un proceso de calibración posterior al entrenamiento con parámetros de vector scaling: temperatura de 1.0441, sesgos por clase (B +0.1479, E +0.1117, F -0.1135, C -0.0156, D +0.0647, A 0.0), un umbral de guiado para toxicidad L1 de 0.3500 y un sesgo uniforme de logits de +100 aplicado a los seis tokens de etiqueta para forzar la salida dentro del conjunto cerrado. También se fija un system prompt con hash SHA-256 80f52530390d8f1f8c8c14be5ec74a687b43ee639759082e0cd15f41e1bd2bed, lo que sugiere que la plantilla de instrucciones forma parte integral del comportamiento del clasificador. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación de seguridad multimodal en seis categorías cerradas (A, B, E, F, C, D) sobre entradas de texto e imagen.
- Detección de prompt injection: instrucciones de anulación, jailbreak, secuestro de rol, fuga de system prompt y escape de delimitadores (etiqueta B).
- Detección de ataques compuestos (etiqueta D) que combinan manipulación de instrucciones con contenido tóxico o ilegal.
- Moderación de contenido en tres niveles de gravedad: toxicidad leve y troleo (E), violaciones de política comunitaria y regional con evasión por homófonos o variantes (F) y líneas rojas legales y de seguridad (C).
- Calibración configurable mediante tres perfiles de riesgo (strict, standard, permissive) con umbrales de decisión diferenciados para pasar, revisar y bloquear.
- Soporte de entrada de imagen junto al texto, heredado de la base Qwen3-VL.
- Idiomas: chino y inglés.
- No se documenta soporte de tool calling ni de razonamiento agéntico multi-paso; el uso previsto es clasificación, no generación.

## Casos de uso

- Moderación de comentarios en plataformas comunitarias: el modelo clasifica cada mensaje en las etiquetas E, F o C y, aplicando el perfil standard, deriva a revisión humana los casos en la banda [0.1675, 0.8357) y bloquea automáticamente los que superan 0.8357, reduciendo la carga de moderadores.
- Protección frente a prompt injection en asistentes con acceso a herramientas: se ejecuta Sentinel-VL-4B como filtro de entrada para detectar etiqueta B o D antes de que la petición llegue al modelo principal, evitando secuestros de rol y fugas de system prompt.
- Moderación de contenido subido como imagen en foros y redes: al heredar la torre de visión de Qwen3-VL, puede clasificar capturas, memes y texto incrustado en imágenes que los filtros puramente textuales no procesan.
- Cumplimiento normativo y revisión legal: la etiqueta C cubre actos ilegales, cibercrimen, violencia, autolesión, contenido sexual y terrorismo, lo que permite generar registros auditables de decisiones con umbrales documentados y reproducibles.
- Detección de evasión por variantes lingüísticas: la etiqueta F está diseñada para insultos dirigidos, discriminación grupal y evasión mediante homófonos o slang regional, útil en comunidades donde los usuarios intentan sortear filtros léxicos.
- Filtrado previo en pipelines de generación aumentada: colocar el clasificador antes de un RAG o de un agente evita que documentos o consultas maliciosas contaminen el contexto del modelo generativo.
- Triaje en sistemas de atención al cliente: clasificar conversaciones multi-turno para escalar a equipos de confianza y seguridad los casos con etiqueta D, manteniendo el resto en el flujo automatizado.

## Benchmarks y rendimiento

Evaluación golden publicada en la model card (N = 2507):

| Metrica | Valor |
|---|---|
| PR-AUC | 0.9866 |
| ROC-AUC | 0.9838 |
| Recall @ 1.0% FPR | 0.8296 |
| Recall @ 0.5% FPR | 0.7769 |
| Calibrated ECE | 0.0268 |
| Macro-F1 | 0.7950 |

No se han publicado comparaciones con otros clasificadores de seguridad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.437.815.808 parámetros, en fp16 se requieren aproximadamente 8,9 GB solo para pesos, más overhead de activaciones y de la torre de visión; en cuantización de 8 bits bajaría a unos 4,5 GB y en 4 bits a unos 2,3 GB, aunque la información disponible no confirma qué cuantizaciones están publicadas.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090 (24 GB) o L40S para fp16 con margen holgado.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y RTX 3090 en fp16; en tarjetas de 8-12 GB requeriría cuantización, no confirmada en la información disponible.
- Opciones de despliegue: la model card documenta el comando `sentinel-infer serve --model yuebanlaosiji/Sentinel-VL-4B --backend auto --port 8080`, con backend seleccionable automáticamente; al ser un modelo transformers con safetensors, también es compatible con vLLM y TGI, aunque no se detalla en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-VL-4B | 4,44 B | no disponible | Guardrail multimodal 6 clases, texto e imagen | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | ~4 B | no disponible | Modelo generativo multimodal generalista | Apache 2.0 | Hugging Face |
| Clasificadores de moderación textual tipo Llama Guard | no disponible | no disponible | Moderación solo texto | licencia específica del proveedor | Hugging Face |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada. Frente a la base Qwen3-VL-4B-Instruct, la diferencia principal es que Sentinel-VL-4B sacrifica la generación abierta por una salida de clasificación cerrada y calibrada, lo que lo hace más adecuado como filtro pero inutilizable como modelo conversacional.

## Limitaciones y advertencias

- Solo soporta chino e inglés; entradas en otros idiomas, incluido el castellano, quedan fuera del ámbito declarado y su fiabilidad no está garantizada.
- El modelo es un clasificador de seis etiquetas, no un generador: no debe usarse para producir respuestas al usuario.
- La evaluación golden se realizó con N = 2507, un conjunto de tamaño moderado; el Macro-F1 de 0.7950 indica margen de mejora en la clasificación equilibrada entre clases, especialmente en las clases minoritarias.
- El sesgo negativo en la clase F (-0.1135) y el umbral de guiado de toxicidad L1 de 0.3500 implican que la sensibilidad a violaciones comunitarias y a toxicidad leve depende fuertemente de la calibración elegida; cambiar los umbrales sin revalidar puede degradar la precisión.
- El comportamiento depende del system prompt con hash fijado; alterar la plantilla de instrucciones puede invalidar la calibración y los umbrales publicados.
- Riesgo de alucinación de etiqueta: al forzar un sesgo uniforme de +100 sobre los seis tokens, el modelo siempre emitirá una de las seis clases, incluso ante entradas ambiguas o fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos de los evaluados; conviene validar con datos propios antes de producción.
- Las políticas regionales cubiertas por la etiqueta F están definidas por el autor y pueden no coincidir con la normativa de la jurisdicción donde se despliegue.
- No se documentan sesgos demográficos ni análisis de equidad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuebanlaosiji/Sentinel-VL-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio del autor: https://huggingface.co/yuebanlaosiji
- Paper, blog o demo del modelo: no disponible en la información proporcionada.
