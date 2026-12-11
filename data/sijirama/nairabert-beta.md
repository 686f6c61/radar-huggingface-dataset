# sijirama/nairabert-beta

## Resumen

NairaBERT (identificador `sijirama/nairabert-beta`) es un modelo de lenguaje enmascarado (masked language model, MLM) de 45,7 millones de parámetros desarrollado por el usuario sijirama. Está pensado para la experimentación con texto en inglés nigeriano y pidgin nigeriano, y emplea un tokenizador WordPiece personalizado junto con un codificador Transformer bidireccional de reducidas dimensiones entrenado con el objetivo clásico de modelado de lenguaje enmascarado.

El modelo se publica como una beta de investigación: el autor indica explícitamente que no se ha evaluado sobre ningún benchmark held-out y que no reclama calidad en tareas downstream. Su interés actual radica en ser una pieza compacta y ligera (0,2 GB de repositorio) para estudiar tokenización y comportamiento de representaciones en variedades del inglés de Nigeria y el pidgin nigeriano, un ámbito con muy pocos recursos públicos.

Arquitectura de tipo BERT con 4 capas, tamaño oculto de 512, 4 cabezas de atención y ventana máxima de 512 tokens. No es un modelo conversacional ni generativo autoregresivo: solo predice tokens enmascarados. La licencia no está especificada en los artefactos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional personalizado con cabeza MLM |
| Parametros totales | 45.672.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF, AWQ, GPTQ ni similares) |
| Idiomas soportados | inglés nigeriano y pidgin nigeriano (según la model card); distribución exacta no documentada |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Otras especificaciones declaradas por el autor: tamaño oculto 512, 4 capas de encoder, 4 cabezas de atención, tamaño de feed-forward 2048, vocabulario de 32.000 tokens WordPiece, tokenizador WordPiece con lowercasing entrenado a partir de un tokenizador BERT uncased, enmascaramiento del 15% de tokens (80% `[MASK]`, 10% token aleatorio, 10% sin cambio).

## Arquitectura y entrenamiento

El modelo es un codificador Transformer bidireccional con una cabeza de modelado de lenguaje enmascarado, de dimensiones reducidas (4 capas, hidden 512, 4 cabezas, FFN 2048). El tokenizador es un WordPiece con lowercasing derivado de un tokenizador BERT uncased, con vocabulario de 32.000 entradas. La arquitectura requiere código personalizado incluido en el repositorio, por lo que su carga exige `trust_remote_code=True`.

El autor documenta el uso de Adam con tasa de aprendizaje `5e-5`, tamaño de lote 32 y hasta 20 épocas. El checkpoint disponible se denomina `step_50500`. El tamaño exacto del corpus de entrenamiento y su composición no están documentados en los artefactos publicados, y el corpus original no se incluye en el repositorio, por lo que el preentrenamiento no es reproducible a partir de este repositorio. No se documenta RLHF, DPO ni ninguna innovación técnica adicional (no hay decodificación especulativa, atención lineal ni mecanismos híbridos SSM).

## Capacidades

- Predicción de tokens enmascarados (fill-mask) sobre texto similar al corpus de entrenamiento.
- Estudio de tokenización y de comportamiento de representaciones para inglés nigeriano y pidgin nigeriano.
- Generación de representaciones contextuales a nivel de token (no validadas como embeddings de frase de propósito general).
- No soporta generación de texto autoregresiva ni modo conversacional.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Cobertura multilingüe limitada a las variedades mencionadas; no hay evaluación de otras lenguas nigerianas.
- No incluye visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en tokenización del pidgin nigeriano: usar el tokenizador WordPiece personalizado para analizar cómo se segmentan términos y expresiones del pidgin frente a tokenizadores multilingües genéricos, y medir la fertilidad de tokens sobre corpus propios.
- Estudio de representaciones contextuales: extraer estados ocultos del encoder para analizar similitudes léxicas y semánticas en pares de frases en inglés nigeriano, siempre con validación empírica propia antes de usar esas representaciones en producción.
- Prototipado de tareas de relleno de huecos (cloze) en textos nigerianos: emplear el pipeline `fill-mask` para experimentos docentes o de anotación asistida donde se quiera sugerir la palabra enmascarada en una frase.
- Base para fine-tuning ligero en tareas de clasificación de texto nigeriano: al tener solo 45,7 M de parámetros, se puede afinar en una única GPU de consumo para tareas como detección de idioma o clasificación de registros, aunque el autor advierte que requiere evaluación específica.
- Evaluación comparativa de recursos lingüísticos de bajos recursos: usar el modelo como línea base de tamaño reducido en estudios que comparen arquitecturas BERT pequeñas sobre variedades del inglés de Nigeria.
- Pruebas de integración y pipelines de ML: por su reducido tamaño (0,2 GB), sirve para validar flujos de carga con `trust_remote_code`, pruebas de humo y scripts de evaluación MLM en entornos de CI o de desarrollo con CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se reporta ninguna puntuación held-out y que las pruebas incluidas son únicamente pruebas de humo de integración (carga del modelo, formas de logits finitas, IDs top-k válidos y pérdida MLM finita) ejecutadas con PyTorch 2.9.1 en CPU y Transformers 5.20.2. El script `scripts/evaluate_mlm.py` permite calcular entropía cruzada media sobre tokens enmascarados y su exponente (pseudo-perplejidad de tokens enmascarados, no perplejidad autoregresiva), pero requiere un corpus held-out aportado por el usuario.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 45,7 M de parámetros; en la práctica, unos pocos cientos de MB incluyendo activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una GTX 1650, RTX 3060, RTX 4090 o incluso CPU son adecuadas.
- Cabe holgadamente en cualquier GPU de consumo actual e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` con `AutoModelForMaskedLM` y `trust_remote_code=True`; el uso con vLLM, llama.cpp, Ollama o TGI no está documentado y, al ser un modelo MLM no generativo, no encaja en los pipelines de chat de esas herramientas.
- Latencia y throughput: no disponibles; el autor solo reporta pruebas de humo en CPU con PyTorch 2.9.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NairaBERT (sijirama/nairabert-beta) | 45,7 M | 512 | MLM | no disponible | Hugging Face |
| BERT-base uncased | 110 M | 512 | MLM | Apache 2.0 | Hugging Face |
| DistilBERT base uncased | 66 M | 512 | MLM | Apache 2.0 | Hugging Face |
| AfroBERT / AfroXLMR (referencias del ámbito africano) | variable (decenas a cientos de M) | 512 | MLM y clasificación | variable según checkpoint | Hugging Face |

La comparación con AfroBERT o AfroXLMR se ofrece como referencia de categoría (modelos multilingües africanos); no se dispone de resultados de benchmarks de NairaBERT que permitan comparar rendimiento. Los datos de los modelos alternativos son los publicados por sus respectivos autores.

## Limitaciones y advertencias

- El corpus de entrenamiento, su fuente, proceso de recolección, licencia y distribución lingüística exacta no están documentados.
- No se ha evaluado en análisis de sentimiento, clasificación, reconocimiento de entidades, traducción, recuperación ni ninguna otra tarea downstream; se requiere fine-tuning y evaluación específica.
- Las salidas pueden ser inexactas, sesgadas o inapropiadas, y la cobertura puede variar entre lenguas, dialectos, dominios y estilos de escritura nigerianos.
- El tokenizador es uncased: no se preserva la información de mayúsculas y minúsculas.
- No está pensado para decisiones de alto riesgo ni como asistente conversacional.
- No se especifica licencia del modelo ni de los datos de entrenamiento; es necesario verificar los derechos de uso antes de redistribuir o emplear comercialmente.
- El preentrenamiento no es reproducible a partir del repositorio: faltan el corpus original y la especificación completa del entorno de entrenamiento.
- Requiere `trust_remote_code=True` y revisión previa del código personalizado incluido en el repositorio.
- No se han validado sus representaciones como embeddings de frase de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sijirama/nairabert-beta
- Script de evaluación MLM incluido en el repositorio: `scripts/evaluate_mlm.py` (referenciado en la model card)
- Pruebas de humo incluidas en el repositorio: `tests/` (ejecutables con `python -m unittest discover -s tests -v`)
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
