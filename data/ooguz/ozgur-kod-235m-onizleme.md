# ooguz/ozgur-kod-235m-onizleme

## Resumen

Özgür Kod 235M (Önizleme) es un modelo de lenguaje especializado en código, entrenado desde cero por el desarrollador independiente ooguz dentro del proyecto Özgür Yapay Zeka (Inteligencia Artificial Libre). Con 239.111.168 parámetros, es un modelo pequeño orientado a la generación y al rellenado de código en modo fill-in-the-middle (FIM), pensado para integrarse en editores y entornos locales con requisitos de hardware muy modestos. Su arquitectura replica exactamente la implementación `qwen3` de llama.cpp, de modo que el archivo GGUF funciona en llama.cpp y Ollama sin conversión previa.

El modelo forma parte de una iniciativa de reproducibilidad total: código, datos y proceso de entrenamiento son públicos, y los pesos se pueden regenerar a partir del mismo pipeline. Se distribuye bajo licencia CC BY-SA 4.0 y soporta turco e inglés, con un tokenizador BPE de 32.768 entradas a nivel de byte. Su ventana de contexto es de 2048 tokens, suficiente para fragmentos de código y tareas de autocompletado, pero no para repositorios completos.

La versión publicada se etiqueta explícitamente como "önizleme" (vista previa) porque el corpus de entrenamiento kod-v1 incluye dos fuentes cuya licencia libre está en discusión (348 documentos de traducción de Bianet y 15.686 documentos del Boletín Oficial turco). El autor anuncia una versión limpia con el corpus kod-v2, en la que la intersección documental con las listas excluidas es cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (RMSNorm, QK-norm, NEOX RoPE, SwiGLU, embeddings atados) |
| Parametros totales | 239.111.168 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF f16 publicado; al ser arquitectura `qwen3` en llama.cpp, admite las cuantizaciones estándar de llama.cpp (Q4_K_M, Q5_K_M, Q8_0, etc.) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | CC BY-SA 4.0 (pesos); código GPL-3.0-or-later; datos con sus licencias originales |
| Formato de pesos | safetensors (float32) y GGUF (f16, 479.419.520 bytes, 178 tensores) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 16 capas, dimensión de modelo 1024, 16 cabezas de atención de 64 dimensiones cada una, FFN de 2816 y vocabulario de 32.768 tokens. Usa RMSNorm con epsilon 1e-6, normalización de queries y claves (QK-norm), RoPE en variante NEOX con theta 10.000, activación SwiGLU y embeddings de entrada y salida atados (la capa de salida reutiliza `tok.weight`). La implementación de referencia es la clase `KodModel` del repositorio `kod_ana/egit/kod_model.py`, no el formato estándar de Hugging Face `transformers`.

El entrenamiento cubrió 38.150 pasos con un lote efectivo de 131.072 tokens (8 × 8 de acumulación × 2048), lo que suma aproximadamente 5.000 millones de tokens vistos. Se usó AdamW con weight decay 0,1, clipping 1,0, pico de learning rate 3e-4 con decaimiento coseno hasta 3e-5 y 2000 pasos de calentamiento, en precisión bf16 y semilla 1234. El corpus kod-v1 (5.239.837.572 tokens) se compone de un 51,3 % de código Debian trixie main con licencias permisivas (MIT, BSD, Apache-2.0, ISC, CC0; 18.315 paquetes), un 30,6 % de inglés, un 10,7 % de turco, un 6,0 % de código matemático (AFP, mathlib4, Metamath, con peso ×2), un 0,9 % de documentación de software (CPython, PostgreSQL, Rust Book, Go, MDN, PHP, python-docs-tr, Laravel, ×2) y un 0,6 % de datos paralelos en-tr vía OPUS.

La innovación principal es el entrenamiento FIM con probabilidad 0,5, orden SPM (sufijo, prefijo, medio, fin) y longitudes de fragmento de 256, 512, 1024 y 2048 tokens, con un máximo de 256 tokens en la parte central. Los pesos se publicaron tras entrenar en una NVIDIA A100-SXM4-40GB en Google Colab, con verificación de reproducibilidad bit a bit en dos ejecuciones de 100 pasos previas al entrenamiento.

## Capacidades

- Generación de código y autocompletado en modo fill-in-the-middle con los tokens especiales `<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>` y `<|fim_end|>`.
- Rellenado en línea (infill) compatible con el endpoint `/infill` de llama.cpp y con extensiones de editor como llama.vim y llama.vscode.
- Generación de texto convencional mediante `/completion` o `llama-cli`.
- Soporte bilingüe turco-inglés, con especial énfasis en documentación técnica y código en ambos idiomas.
- Cobertura de código de paquetes Debian, documentación de Python, PostgreSQL, Rust, Go, PHP y Laravel.
- Capacidad limitada de razonamiento matemático por la inclusión de AFP, mathlib4 y Metamath en el corpus.
- No dispone de tool calling, function calling, modo de razonamiento extendido, visión ni audio.
- No está diseñado para razonamiento multi-paso ni para uso como agente autónomo.

## Casos de uso

- Autocompletado en editores de código: el modelo se conecta al endpoint `/infill` de llama.cpp con `--spm-infill` y completa huecos entre prefijo y sufijo en tiempo real, con latencia muy baja gracias a sus 235M de parámetros.
- Asistente local para desarrolladores en turco: genera docstrings, comentarios y mensajes de error en turco e inglés, aprovechando el 10,7 % de corpus turco y la documentación python-docs-tr.
- Rellenado de plantillas y esqueletos de funciones: dado un prefijo con la firma y un sufijo con la llamada de prueba, el modelo produce el cuerpo de la función, como en el ejemplo `def topla(a, b):` del model card.
- Docencia y prototipado de modelos: al ser reproducible desde cero y con código y datos abiertos, sirve para experimentos académicos sobre entrenamiento FIM y tokenizadores BPE.
- Despliegue en hardware de gama baja: cabe en CPU o en GPUs de consumo con cuantización Q4, lo que permite asistentes de código offline en portátiles sin GPU dedicada.
- Integración en pipelines de documentación: generación de ejemplos de uso y fragmentos de código para manuales de proyectos con licencias permisivas, dado el sesgo del corpus hacia Debian main.
- Filtrado y análisis de código en turco: clasificación y generación de fragmentos para herramientas internas de equipos que trabajan en turco e inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card solo reporta pérdidas de validación sobre 20 × 8 × 2048 tokens en el último paso, con una tabla encabezada por la columna "debian" que queda truncada en la información proporcionada, por lo que no se pueden reproducir cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en f16 (GGUF de 479 MB) y alrededor de 0,2-0,3 GB con cuantizaciones Q4.
- GPU recomendadas: cualquier GPU con 1 GB o más de VRAM; el entrenamiento se realizó en una NVIDIA A100-SXM4-40GB, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX o iGPU con al menos 1 GB de memoria, e incluso en CPU pura.
- Opciones de despliegue: llama.cpp (`llama-server` con `--spm-infill`, `llama-cli`), Ollama mediante Modelfile, y PyTorch con la clase `KodModel` del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en GPU moderna y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Özgür Kod 235M (Önizleme) | 239M | 2048 | CC BY-SA 4.0 | Hugging Face, GGUF f16 | FIM nativo, turco e inglés, entrenado desde cero |
| Qwen2.5-Coder-0.5B | 500M (aprox.) | 32.768 | Apache 2.0 | Hugging Face, GGUF | Mayor tamaño y contexto; no entrenado específicamente en turco |
| StarCoder2-3B | 3B | 16.384 | BigCode OpenRAIL-M | Hugging Face, GGUF | Mucho mayor, requiere más VRAM; FIM soportado |
| CodeGemma-2B | 2B | 8192 | Gemma Terms of Use | Hugging Face, GGUF | FIM soportado; licencia más restrictiva |

Los datos de los modelos comparables provienen de conocimiento general y no de la información proporcionada; no se dispone de comparaciones de rendimiento publicadas entre este modelo y las alternativas.

## Limitaciones y advertencias

- Estado de vista previa: el corpus kod-v1 incluye 348 documentos de traducción de Bianet y 15.686 documentos del Boletín Oficial turco cuya licencia libre es discutible, lo que puede afectar al uso comercial y a la redistribución.
- Licencia CC BY-SA 4.0: obliga a compartir bajo la misma licencia las obras derivadas, lo que puede ser incompatible con productos propietarios.
- Contexto limitado a 2048 tokens: no admite repositorios completos ni conversaciones multi-turno largas.
- Solo turco e inglés: el rendimiento en otros idiomas, incluido el castellano, no está garantizado.
- Riesgo de alucinación en código: al ser un modelo pequeño entrenado con unos 5.000 millones de tokens, puede generar APIs inexistentes o sintaxis incorrecta.
- Sin tool calling ni capacidades de agente: no es adecuado para flujos autónomos ni para integración con funciones externas.
- Sesgos de corpus: el 51,3 % del entrenamiento proviene de Debian main, lo que puede infrarrepresentar otros ecosistemas y estilos de código.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, por lo que la evaluación debe hacerse en el caso de uso concreto.
- Formato de pesos no estándar en safetensors: requiere la clase `KodModel` del repositorio, no es cargable directamente con `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ooguz/ozgur-kod-235m-onizleme
- Repositorio del proyecto: https://github.com/ooguz/ozgur-yz
- Implementación del modelo: https://github.com/ooguz/ozgur-yz/blob/main/kod_ana/egit/kod_model.py
- Tokenizador: https://github.com/ooguz/ozgur-yz/blob/main/kod_ana/tokenizer/bpe_kod.py
- Release de la versión: https://github.com/ooguz/ozgur-yz/releases/tag/kod-235m-onizleme
- Dataset: https://huggingface.co/datasets/ooguz/ozgur-yz-veri
