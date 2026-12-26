# zippo-2026/vreader-models

## Resumen

V-Reader models es un repositorio de modelos de síntesis de voz (text-to-speech) en formato ONNX publicado por el usuario zippo-2026. No es un modelo entrenado desde cero, sino un empaquetado de terceros orientado a una aplicación llamada V-Reader: reúne exportaciones y variantes de Kokoro-82M (en y zh), Bambu Breeze v1.1 (vi) y VieNeu-TTS v3 Nano (vi), reorganizadas para su consumo directo en inferencia local.

El repositorio ocupa 1,2 GB y se distribuye con licencia Apache 2.0, manteniendo los derechos de los autores originales. Su relevancia práctica es acotada pero útil: ofrece en un único lugar los ficheros ONNX con pesos externalizados en `.data`, estilos de voz en `.npy` y recursos auxiliares de conversión de grafemas a fonemas, lo que simplifica el despliegue de TTS multilingüe (vietnamita, inglés y chino) sin infraestructura pesada.

Dado su formato ONNX, está pensado para ejecutarse en CPU o GPU con ONNX Runtime, encajando en aplicaciones de lectura de texto en dispositivos de bajos recursos más que en servicios de generación de voz de alta fidelidad a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos TTS de terceros; Kokoro-82M, Bambu Breeze v1.1 y VieNeu-TTS v3 Nano en formato ONNX) |
| Parametros totales | 82M en Kokoro-82M; no disponible para el resto de modelos incluidos |
| Parametros activos | No disponible (no son modelos MoE) |
| Longitud de contexto | No disponible (no aplica a modelos TTS) |
| Tipos de cuantizacion | int8 en pesos MatMul, Gemm y LSTM de la variante vi/ (Bambu Breeze); pesos externalizados en ficheros `.data` |
| Idiomas soportados | vietnamita (vi), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externalizados en `.data`; estilos de voz en `.npy`; repo con safetensors/ONNX |

## Arquitectura y entrenamiento

El repositorio no incluye entrenamiento propio. Agrupa modelos TTS entrenados por terceros, cada uno en su carpeta por idioma de lectura:

- `vi/`: variante basada en Bambu Breeze v1.1 de Achilles822, con pesos MatMul, Gemm y LSTM cuantizados a int8, pesos movidos a ficheros `.data` externos y estilos de voz almacenados como `.npy`.
- `en/`: Kokoro-82M v1.0 de hexgrad, exportación ONNX de onnx-community (revisión dd4401a), con pesos externalizados en un `.data`.
- `zh/`: Kokoro-82M v1.1-zh de hexgrad, exportación ONNX de onnx-community (revisión 6cc0f0d), también con pesos externalizados.
- `vi-vieneu/`: VieNeu-TTS v3 Nano de Phạm Nguyễn Ngọc Bảo (Apache 2.0, commit 58743fbd), con pesos externalizados, constantes y voces predefinidas en `.npy`, y ficheros de clonación de voz excluidos.
- `en/fallback/` y `zh/fallback/`: recursos de conversión de grafemas a fonemas de PeterReid (`graphemes_to_phonemes_en_us`) para inglés estadounidense.

Detalles de entrenamiento (tokens, datasets, RLHF/DPO) no están documentados en la información disponible y corresponden a los modelos originales, no a este repo.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en vietnamita, inglés y chino.
- Selección de estilos de voz mediante ficheros `.npy` en las variantes en y zh.
- Conversión grafema-fonema para inglés estadounidense (recursos fallback).
- Ejecución con ONNX Runtime, adecuada para inferencia local en CPU o GPU.
- Cuantización int8 de determinadas capas en la variante vietnamita para reducir huella de memoria.
- No consta soporte de tool calling, agentes, visión ni razonamiento; el pipeline es exclusivamente text-to-speech.
- La clonación de voz de VieNeu-TTS no está incluida en este repositorio.

## Casos de uso

- Lectura de texto en aplicaciones móviles o de escritorio: el conjunto de ficheros ONNX permite a la app V-Reader reproducir contenido escrito en inglés, chino y vietnamita con un único formato de inferencia, sin depender de la nube.
- Accesibilidad para personas con discapacidad visual: integrar el modelo en lectores de pantalla que convierten texto a audio en tiempo real en dispositivos con poca VRAM o solo CPU.
- Contenido educativo multilingüe: generar narraciones en portugués no aplica; en concreto, locuciones en inglés y chino para cursos o material de estudio, aplicando estilos de voz predefinidos en `.npy`.
- Prototipado de asistentes de voz locales: usar Kokoro-82M (el modelo de menor tamaño del repo, 82M parámetros) para validar pipelines de TTS sin coste de API en entornos de desarrollo.
- Aplicaciones en vietnamita con requisitos de memoria estrictos: la variante cuantizada a int8 de Bambu Breeze reduce el tamaño de las capas MatMul, Gemm y LSTM, útil en dispositivos embebidos o móviles de gama media.
- Preprocesamiento lingüístico en inglés: reutilizar los recursos de tareas como grapheme-to-phoneme (grafemas a fonemas) para normalizar texto y fonemas en otros sistemas de voz教育培训: no; en otros sistemas de voz o en pipelines de NLP.
- Integración en aplicaciones de lectura con selección de voz: los `.npy` de estilos permiten cambiar de voz sin reentrenar ni reexportar el O

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: el repo completo ocupa 1,2 GB; el modelo en primer plano (Kokoro-82M) requiere autour de 1-2 GB de RAM en CPU para inferencia ONNX. La variante int8 de vi reduce el uso de memoria respecto a los pesos en flotante.
- GPU: no se especifican modelos concretos; cualquier GPU con soporte de ONNX Runtime (CUDA o DirectML) puede acelerar la inferencia, pero el objetivo del empaquetado es funcionar también en CPU.
- GPU de consumo: al tratarse de modelos de 82M parámetros, cabe sobradamente en GPU de consumo como las RTX 3060/4060 o superiores; no se indica VRAM exacta.
- Despliegue: ONNX Runtime es la vía natural; no constan configuraciones para vLLM, llama.cpp ni TGI (no aplican a modelos TTS en ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| V-Reader models | 82M (Kokoro) y no disponible en el resto | No aplica | vi, en, zh | Apache 2.0 | ONNX |
| Kokoro-82M | 82M | No aplica | en (principal), otros segun variante | Apache 2.0 | PyTorch / ONNX |
| Bambu Breeze v1.1 | No disponible | No aplica | vi | No disponible (original) | No disponible |
| VieNeu-TTS v3 Nano | No disponible | No aplica | vi | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- No es un modelo propio: es un repositorio de redistribución; los derechos de los modelos originales permanecen en sus autores y cualquier incidencia (sesgos, calidad lingüística) es responsabilidad de los modelos subyacentes.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta, lo que indica que no cuenta con validación comunitaria.
- La conversión a int8 y la externalización de pesos son modificaciones del autor del repo sin documentación de impacto en la calidad de la voz; pueden introducir artefactos audibles.
- La clonación de voz de VieNeu-TTS ha sido deliberadamente excluida, por lo que esa capacidad no está disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias y atribuciones de cada modelo original, especialmente Bambu Breeze, cuya licencia no figure en la información disponible.
- Sin información sobre robustez ante texto no normalizado, abreviaturas o caracteres fuera del alfabeto de cada idioma.
- No hay datos de latencia real; en aplicaciones en tiempo real conviene medir en el dispositivo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/zippo-2026/vreader-models
- Bambu Breeze v1.1 (Achilles822): https://huggingface.co/Achilles822/bambu-breeze
- Kokoro-82M (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- Kokoro-82M v1.1-zh (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- graphemes_to_phonemes_en_us (PeterReid): https://huggingface.co/PeterReid/graphemes_to_phonemes_en_us
- VieNeu-TTS v3 Nano (pnnbao-ump): https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Nano
