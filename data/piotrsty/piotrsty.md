# PiotrSty/PiotrSty

## Resumen

PiotrSty es un repositorio de Hugging Face que agrupa una coleccion de tokenizadores y modelos auxiliares desarrollados por el usuario PiotrSty. No se trata de un modelo de lenguaje generativo al uso, sino de un espacio paraguas que recopila varios artefactos: tokenizadores byte-level BPE para polaco e idiomas indios, modelos de OCR para polaco y autoencoders dispersos (SAE). El repositorio principal actua como indice y escaparate de estos recursos, con la model card describiendo cada componente y enlazando a sus repositorios individuales.

La relevancia del proyecto radica en su enfoque en la eficiencia de tokenizacion para idiomas distintos del ingles. Los tokenizadores polacos utilizan tecnicas como SuperBPE (merges cross-word) y decodificacion shortest-path para lograr una compresion lossless (round-trip 100%, 256/256 byte-tokenes) y maximizar la metrica de bytes por token en el corpus PL dynaword. El tokenizador HIP-tokenizer alcanza 6.05 bytes/token en la clase de 256K, posicionandose como el primero de su clase segun la model card.

El repositorio no describe un modelo de lenguaje con parametros, contexto o arquitectura transformer completa, por lo que la ficha se centra en documentar los componentes disponibles y sus caracteristicas tecnicas segun la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizadores byte-level BPE / SuperBPE / shortest-path; modelos OCR (trocr-pl, slayer-ocr basado en Qwen3-VL); SAE (gollem-v5/v6) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Polaco (tokenizadores y OCR); idiomas indios (HIP-indic-256k, 8 idiomas FLORES-200) |
| Licencia | Apache-2.0 (segun la model card para los tokenizadores) |
| Formato de pesos | No disponible (tokenizadores compatibles con `transformers` y `tokenizers`; slayer-vision-onnx en formato ONNX) |

## Arquitectura y entrenamiento

Los tokenizadores siguen una receta comun: byte-level BPE combinado con SuperBPE (merges cross-word) y decodificacion shortest-path, manteniendo el alfabeto completo de 256 bytes para garantizar round-trip lossless. La model card cita las tecnicas SuperBPE (Liu 2025) y MinGram (Land & Arnett 2025) como base metodologica. Se ofrecen variantes con vocabularios de 32K, 64K, 128K y 256K tokens, tanto para polaco como para idiomas indios (HIP-indic-256k, con paridad de 1.116 en hindi y 1.265 en bengali sobre 8/8 idiomas FLORES-200).

Los modelos OCR incluyen trocr-pl (variantes base, mixed y aug) y slayer-ocr, este ultimo basado en Qwen3-VL, ademas de slayer-vision-onnx para despliegue en ONNX. Los SAE gollem-v5 y gollem-v6 son autoencoders dispersos. No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset ni procesos de RLHF/DPO.

## Capacidades

- Tokenizacion lossless de texto polaco con round-trip 100% y 256/256 byte-tokenes.
- Tokenizacion multilingue para idiomas indios (8 idiomas FLORES-200) con paridad competitiva frente a Havon v4 y Sarvam-M.
- Compresion eficiente medida en bytes por token sobre el corpus PL dynaword.
- OCR para polaco mediante trocr-pl y slayer-ocr (Qwen3-VL).
- Despliegue de vision en ONNX mediante slayer-vision-onnx.
- Extraccion de caracteristicas dispersas mediante SAE (gollem-v5/v6).
- Compatibilidad con las librerias `transformers` y `tokenizers`.

## Casos de uso

- Entrenamiento de modelos de lenguaje en polaco: usar HIP-tokenizer (256K) para reducir el numero de tokens por documento y mejorar la eficiencia de entrenamiento, dado su rendimiento de 6.05 bytes/token en PL dynaword.
- Procesamiento de corpus indios: emplear HIP-indic-256k para tokenizar texto en hindi, bengali y otros idiomas FLORES-200 con paridad competitiva, util en pipelines multilingues de NLP.
- Digitalizacion de documentos polacos: integrar trocr-pl o slayer-ocr en pipelines de OCR para extraer texto de imagenes y PDFs escaneados en polaco.
- Despliegue en produccion con ONNX: usar slayer-vision-onnx para inferencia de vision en entornos con restricciones de runtime, sin dependencia de PyTorch.
- Analisis de representaciones internas: aplicar los SAE gollem-v5/v6 para interpretar activaciones de modelos y estudiar caracteristicas dispersas.
- Evaluacion de tokenizadores: utilizar las variantes de 32K a 256K para comparar trade-offs entre tamano de vocabulario y eficiencia de compresion en tareas downstream.
- Investigacion en tokenizacion cross-word: emplear SuperBPE y shortest-path decode como referencia para desarrollar tokenizadores propios en idiomas de baja representacion.

## Benchmarks y rendimiento

| Repositorio | Clase | PL dynaword (bytes/token) | Posicion en clase |
|---|---|---|---|
| HIP-tokenizer | 256K | 6.05 | #1 (96k+) |
| HIP-BEAT-256k | 256K | 6.03 | #2 |
| slayer-tokenizer-superbpe-256k | 256K | 5.93 | — |
| HIP-tokenizer-128k | 128K | 5.51 | — |
| HIP-BEAT | 128K | 5.42 | — |
| slayer-tokenizer-superbpe-128k | 128K | 5.40 | — |
| slayer-tokenizer-superbpe-64k | 64K | 4.79 | #2 (64k) |
| slayer-tokenizer-superbpe-32k | 32K | 4.27 | #5 (32k) |

Para HIP-indic-256k se reporta paridad de 1.116 en hindi y 1.265 en bengali sobre 8/8 idiomas FLORES-200, frente a 1.29/1.38 de Havon v4 y ~1.4+ de Sarvam-M. No se han publicado resultados de benchmarks de modelos generativos en la informacion disponible.

## Requisitos de hardware

- Los tokenizadores son artefactos ligeros que no requieren GPU; se ejecutan en CPU con las librerias `transformers` y `tokenizers`.
- Los modelos OCR trocr-pl y slayer-ocr (basado en Qwen3-VL) requieren GPU para inferencia en produccion; no se especifican requisitos concretos de VRAM.
- slayer-vision-onnx permite despliegue en CPU o GPU mediante runtime ONNX.
- Los SAE gollem-v5/v6 no tienen requisitos de hardware documentados.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| HIP-tokenizer (PiotrSty) | Tokenizador 256K | Polaco | Apache-2.0 | Hugging Face |
| Havon v4 | Tokenizador | Indios | No disponible | No disponible |
| Sarvam-M | Modelo/tokenizador | Indios | No disponible | No disponible |
| slayer-tokenizer-superbpe-256k | Tokenizador 256K | Polaco | Apache-2.0 | Hugging Face |

La comparativa se limita a los datos citados en la model card; no se dispone de informacion sobre parametros, contexto o rendimiento de los modelos alternativos.

## Limitaciones y advertencias

- El repositorio PiotrSty/PiotrSty no es un modelo generativo; no debe evaluarse como tal.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto, al no tratarse de un modelo de lenguaje.
- La licencia Apache-2.0 se indica para los tokenizadores; no se especifica la licencia de los modelos OCR ni de los SAE.
- Los benchmarks de tokenizacion proceden de una medicion independiente citada en la model card (Bench Team); no se aportan detalles del protocolo.
- No se documentan requisitos de hardware ni latencias para los componentes de vision.
- La model card esta redactada en polaco; la informacion en castellano es una traduccion resumida y puede omitir matices.

## Enlaces

- Repositorio principal: https://huggingface.co/PiotrSty/PiotrSty
- HIP-tokenizer: https://huggingface.co/PiotrSty/HIP-tokenizer
- HIP-BEAT-256k: https://huggingface.co/PiotrSty/HIP-BEAT-256k
- slayer-tokenizer-superbpe-256k: https://huggingface.co/PiotrSty/slayer-tokenizer-superbpe-256k
- HIP-tokenizer-128k: https://huggingface.co/PiotrSty/HIP-tokenizer-128k
- HIP-BEAT: https://huggingface.co/PiotrSty/HIP-BEAT
- slayer-tokenizer-superbpe-128k: https://huggingface.co/PiotrSty/slayer-tokenizer-superbpe-128k
- slayer-tokenizer-superbpe-64k: https://huggingface.co/PiotrSty/slayer-tokenizer-superbpe-64k
- slayer-tokenizer-superbpe-32k: https://huggingface.co/PiotrSty/slayer-tokenizer-superbpe-32k
- HIP-indic-256k: https://huggingface.co/PiotrSty/HIP-indic-256k
