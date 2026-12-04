# SuhEugene/voca-ru

## Resumen

voca-ru es un modelo de síntesis de voz (text-to-speech) para ruso desarrollado por SuhEugene, entrenado desde cero con la receta tiny-voca. Se trata de un modelo extremadamente compacto: 4,5 millones de parámetros y un grafo ONNX de 21,4 MB, lo que lo sitúa en la categoría de TTS ultraligero apto para ejecución en CPU y en dispositivos con recursos limitados. La versión actual (v2, en la raíz del repositorio) incorpora una nueva voz femenina de narradora y un corpus regenerado con homógrafos de acento resueltos por contexto.

El modelo no realiza conversión de texto a fonemas por sí mismo: recibe identificadores de fonemas y marcas de acento, y devuelve una forma de onda a 24 kHz. El frontend (normalización de números, fechas, dinero, acentuación con RUAccent, fonemas eSpeak NG ruso y mapeo a un inventario de 76 símbolos) se distribuye por separado en Python y Rust. Ofrece dos voces: F2 (femenina, registro grave, ~209–235 Hz) y M2 (masculina, ~126 Hz).

Su relevancia radica en el coste: el entrenamiento completo de la v2 costó 4,57 dólares en una única RTX 4090 durante unas 4 horas, con un corpus sintético generado a partir de Qwen3-TTS-1.7B. El resultado es un TTS de ruso con WER del 1,45 % y CER del 0,37 % sobre 80 clips de test, empaquetado en ONNX (opset 17) y GGUF float32 para su uso en navegador, Rust y Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal TTS (detalles de capas no disponibles); 184 tensores, receta tiny-voca |
| Parametros totales | 4 537 291 (~4,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por enunciado, sin ventana declarada) |
| Tipos de cuantizacion | float32 (ONNX y GGUF); no se documentan otras precisiones |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), GGUF v3 (layout audiocpp), PyTorch checkpoint (inference.pt), safetensors (bundle Rust) |
| Frecuencia de muestreo | 24 kHz |
| Voces | F2 (femenina, ~209–235 Hz) y M2 (masculina, ~126 Hz) |
| Inventario de simbolos | 76 |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo sigue la receta tiny-voca y se exporta como grafo ONNX de opset 17 con entradas `tokens` (ids de fonemas con marcadores de inicio y fin), `stress` (0/1 por id), `voice` (0 = F2, 1 = M2), `speed`, `pitch_shift` (desplazamiento log-F0, 0,058 ≈ un semitono) y `pitch_range`. Devuelve la forma de onda float32 a 24 kHz y las duraciones por id. La exportación ONNX se verificó contra PyTorch con la misma semilla de ruido: duraciones idénticas y diferencia relativa máxima de forma de onda de 0,0017.

El entrenamiento parte de un corpus sintético generado con Qwen3-TTS-1.7B (referencias VoiceDesign y clonación Base) con un LoRA de acento ruso, filtrado por Whisper (WER ≤ 15 %) y un detector de acento. Para la v2 se generaron 19 822 clips (95,0 % pasaron el filtrado) y 16 764 clips / 18,17 h sobrevivieron al alineamiento forzado (93,1 %). El modelo se entrenó 104 000 pasos en una RTX 4090 en aproximadamente 4 horas. Las pérdidas finales reportadas son stft 1,0808, mel 0,4259, pitch normalizado 0,084 y voicing 0,084. El frontend resuelve acentos por frase en Python y Rust; los frontends de navegador y Rust usan un diccionario plano con una sola lectura por forma.

## Capacidades

- Síntesis de voz en ruso a partir de fonemas y marcas de acento, con salida a 24 kHz.
- Dos voces seleccionables: F2 (femenina, narradora cálida) y M2 (masculina).
- Control de velocidad de habla mediante el parámetro `speed`.
- Control de tono mediante `pitch_shift` (log-F0) y `pitch_range`.
- Normalización de texto en el frontend: números, fechas, dinero, letra «ё» y caracteres latinos.
- Acentuación léxica con RUAccent y diccionarios embebidos (150 000 formas, 53 710 entradas de léxico G2P, 68 121 terminaciones).
- Conversión a fonemas eSpeak NG ruso y mapeo a ids del inventario de 76 símbolos.
- Ejecución en CPU mediante ONNX Runtime y en JavaScript mediante GGUF.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Lectura de artículos y boletines en ruso: el modelo convierte texto normalizado a fonemas y genera audio a 24 kHz con la voz F2, adecuada para narración por su registro grave y timbre cálido.
- Audiolibros y contenido largo por fragmentos: al procesar enunciado a enunciado, permite generar capítulos completos concatenando la salida, con control de velocidad para ajustar la duración.
- Asistentes de voz locales para ruso: el grafo ONNX de 21,4 MB se ejecuta en CPU con ONNX Runtime, lo que permite integrarlo en aplicaciones de escritorio o servidores sin GPU.
- Síntesis en el navegador: el GGUF float32 de 28,3 MB con tablas de frontend ruso embebidas se lee directamente con `js/tiny-voca.js`, habilitando TTS del lado del cliente sin backend.
- Sistemas de accesibilidad: lectura de pantalla para usuarios rusoparlantes con latencia baja y sin dependencia de servicios en la nube.
- Pruebas de pronunciación y aprendizaje de ruso: el control de acento y la salida determinista por semilla permiten generar ejemplos de pronunciación de palabras y frases concretas.
- Integración en aplicaciones Rust: el bundle `rust/voca-data.tar.gz` incluye safetensors y el fonemizador con las mismas tablas, para incrustar el TTS en binarios nativos.

## Benchmarks y rendimiento

| Metrica (v2, paso 104 000) | Valor |
|---|---|
| WER (40 frases retenidas × 2 voces, 80 clips) | 1,45 % |
| CER (80 clips) | 0,37 % |
| stft loss | 1,0808 |
| mel loss | 0,4259 |
| pitch loss (normalizada, no semitonos) | 0,084 |
| voicing loss | 0,084 |

Comparación con la v1 (`variants/`): WER de 0,45–0,68 % y CER de 0,29–0,34 %, pero el split de test de la v1 solapaba con el pool general de frases, por lo que las cifras no son directamente comparables con las de la v2. No se han publicado comparaciones con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; el grafo ONNX ocupa 21,4 MB y el GGUF 28,3 MB, por lo que la inferencia cabe en cualquier GPU consumer con margen amplio.
- GPU recomendadas: RTX 4090 para entrenamiento (4 h, 104 000 pasos); para inferencia basta CPU o cualquier GPU con soporte de ONNX Runtime.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider verificado), Node.js con `js/tiny-voca.js` sobre GGUF, aplicación Rust con el bundle `voca-data.tar.gz`, y PyTorch con `inference.pt`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| voca-ru (este) | 4,5 M | no disponible | ruso | Apache 2.0 | ONNX, GGUF, PyTorch |
| Qwen3-TTS-1.7B | 1,7 B | no disponible | no disponible | no disponible | no disponible |
| eSpeak NG | no aplica (sintetizador de formantes) | no aplica | multilingüe | GPL | binario |

Qwen3-TTS-1.7B se usó como profesor para generar el corpus sintético de voca-ru; es dos órdenes de magnitud mayor. eSpeak NG se emplea como frontend de fonemas en voca-ru. No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El timbre de la voz femenina de la v2 no ha sido evaluado por escucha; la model card indica que los samples están en `samples/` y que la voz femenina anterior presentaba un exceso de 1,8 dB en la banda de 2–8 kHz (timbre metálico).
- El diccionario de acentos del runtime es plano: una sola lectura por forma. Frases donde la lectura mayoritaria del corpus es el sentido incorrecto (por ejemplo, `за́мок` = castillo frente a `замо́к` = cerradura) se marcarán como erróneas. Los frontends de navegador y Rust no resuelven homógrafos por contexto; solo el pipeline de entrenamiento y el frontend Python lo hacen.
- El modelo solo acepta fonemas y acentos, no texto crudo: requiere un frontend externo que puede introducir errores de normalización o acentuación.
- Solo soporta ruso; no hay capacidades multilingües.
- Riesgo de alucinación acústica o artefactos en entradas fuera de distribución, aunque no se documenta explícitamente.
- El corpus es enteramente sintético (generado por Qwen3-TTS-1.7B), lo que puede heredar sesgos y limitaciones del profesor.
- Licencia Apache 2.0: permite uso comercial, pero el frontend eSpeak NG es GPL y RUAccent tiene su propia licencia, que deben verificarse por separado.
- El WER de la v2 (1,45 %) no es directamente comparable con el de la v1 por diferencias en el split de test.

## Enlaces

- Hugging Face: https://huggingface.co/SuhEugene/voca-ru
- Receta tiny-voca: https://github.com/n4ze3m/tiny-voca
- Modelo de referencia tiny-voca en Hugging Face: https://huggingface.co/n4ze3m/tiny-voca
