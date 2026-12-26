# Thox-ai/thox-gem-e4b

## Resumen

`thox-gem-e4b` es un adaptador LoRA (entrenado con QLoRA, rango 8 y alpha 8) desarrollado por Thox-ai sobre el modelo base `google/gemma-4-E4B-it`. Su propósito es adaptar el modelo Gemma-4 E4B para el stack propietario ThoxAir, orientado a generación de texto en dispositivo y en el borde (edge). El repositorio, publicado en Hugging Face, contiene el adaptador PEFT junto con una conversión GGUF cuantizada a Q4_K_M para su uso con llama.cpp.

El adaptador se entrenó contra una base cuantizada a 4 bits (`unsloth/gemma-4-e4b-it-unsloth-bnb-4bit`), por lo que la inferencia con el adaptador original requiere bitsandbytes y una GPU CUDA. La build GGUF se obtuvo fusionando el adaptador sobre los pesos completos de `google/gemma-4-e4b-it` y cuantizando a Q4_K_M, un archivo de 5.335.290.176 bytes con verificación SHA-256 documentada.

Es relevante por su enfoque de despliegue dual (adaptador PEFT para GPU y GGUF para CPU/edge) y por su licencia Gemma, aunque carece de resultados de evaluación publicados y no está pensado como asistente público alineado en seguridad sin barreras adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma-4 E4B; no se especifica la arquitectura interna del base |
| Parametros totales | No disponible (el recuento de parametros del repo esta sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit (adaptador original, requiere bitsandbytes); GGUF Q4_K_M (build fusionada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF (`gguf/thox-gem-e4b-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 8 entrenado con QLoRA sobre una base cuantizada a 4 bits (`unsloth/gemma-4-e4b-it-unsloth-bnb-4bit`). El modelo base declarado es `google/gemma-4-E4B-it`, un transformer de la familia Gemma-4 en su variante E4B. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La build GGUF se generó mediante una fusión a nivel de tensores del adaptador sobre los pesos en precisión completa de `google/gemma-4-e4b-it` (294 de 294 objetivos LoRA resueltos), seguida de conversión con `convert_hf_to_gguf.py` y cuantización a Q4_K_M. El autor advierte explícitamente que esta fusión es una aproximación estándar de despliegue para adaptadores QLoRA y no es bit-idéntica a ejecutar el adaptador sobre la base de 4 bits. La plantilla de chat emplea las etiquetas de turno de Gemma (`<start_of_turn>` / `<end_of_turn>`) y el modelo dispone de modo de razonamiento (thinking mode), según la verificación descrita en la model card.

## Capacidades

- Generación de texto conversacional en inglés con la plantilla de chat de Gemma.
- Modo de razonamiento (thinking mode) activo en las respuestas nativas del modelo, según la verificación del autor.
- Despliegue como adaptador PEFT sobre el base en GPU CUDA con bitsandbytes.
- Despliegue en llama.cpp mediante el archivo GGUF Q4_K_M.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Generación de texto en dispositivo y en el borde dentro del stack THOX (objetivo ThoxAir): el adaptador está diseñado específicamente para este escenario, con una build GGUF Q4_K_M de ~5,3 GB apta para ejecución local con llama.cpp.
- Prototipado conversacional en GPU con PEFT: cargar el adaptador sobre `google/gemma-4-E4B-it` con `PeftModel.from_pretrained` permite iterar sobre el comportamiento ajustado sin redistribuir pesos completos.
- Evaluación comparativa de adaptadores QLoRA: el repositorio sirve como referencia reproducible para medir el efecto de fusionar un adaptador QLoRA sobre pesos en precisión completa frente a ejecutarlo sobre la base de 4 bits.
- Integración en pipelines internos de THOX con barreras de seguridad: el autor indica que el modelo no debe exponerse como asistente público sin guardrails de THOX, por lo que encaja en flujos internos controlados.
- Respuestas conversacionales de formato Gemma en herramientas compatibles con llama.cpp: la plantilla de turnos permite integrarlo en interfaces de chat existentes que ya soporten modelos Gemma.
- Experimentación con cuantización Q4_K_M: el archivo GGUF con SHA-256 documentado facilita pruebas de rendimiento y verificación de integridad en entornos de conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no hay ningún resultado de THOX GATE49 publicado para este adaptador y que no se ha ejecutado ninguna evaluación THOX sobre la build fusionada. El único dato de rendimiento reportado es la verificación de carga en llama.cpp con procesamiento de prompt a 12,7 tok/s en el host de conversión.

## Requisitos de hardware

- Adaptador PEFT: requiere GPU CUDA con bitsandbytes para la base de 4 bits; VRAM exacta no disponible.
- Build GGUF: archivo Q4_K_M de 5.335.290.176 bytes (~5,3 GB en disco); la VRAM/RAM necesaria para inferencia no está especificada.
- GPU recomendadas: no disponible (no se indican modelos concretos como A100, H100 o RTX 4090).
- Encaje en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: PEFT + transformers (GPU CUDA con bitsandbytes) y llama.cpp (`llama-cli -m gguf/thox-gem-e4b-q4_k_m.gguf`). No se menciona publicación en Ollama ni soporte de vLLM o TGI.
- Latencia y throughput: 12,7 tok/s de procesamiento de prompt en el host de conversión con llama.cpp; no se reportan más métricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-gem-e4b | No disponible (adaptador sobre Gemma-4 E4B) | No disponible | Sin benchmarks publicados | Gemma | Hugging Face (PEFT + GGUF) |
| google/gemma-4-E4B-it | Variante E4B | No disponible | No disponible | Gemma | Hugging Face |
| unsloth/gemma-4-e4b-it-unsloth-bnb-4bit | Variante E4B cuantizada 4-bit | No disponible | No disponible | Gemma | Hugging Face |

No se dispone de datos comparativos de rendimiento ni de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador original requiere obligatoriamente bitsandbytes y una GPU CUDA; no funciona en CPU sin la build GGUF.
- La build GGUF fusionada no es bit-idéntica al adaptador ejecutado sobre la base de 4 bits, y no ha sido evaluada por THOX.
- Los modelos pequeños cometen errores factuales; el autor recomienda verificar las respuestas importantes.
- No es un asistente público alineado en seguridad: no debe desplegarse sin barreras de THOX.
- Solo soporta inglés según los metadatos del repositorio.
- No hay benchmarks ni evaluación GATE49 publicados, lo que impide validar su calidad frente al base.
- La licencia Gemma impone sus propios términos de uso, que deben revisarse antes de cualquier uso comercial.
- No se especifican sesgos conocidos, longitud de contexto ni número de parámetros verificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/thox-gem-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Base de entrenamiento cuantizada: https://huggingface.co/unsloth/gemma-4-e4b-it-unsloth-bnb-4bit
- Licencia Gemma: consúltese el texto de licencia enlazado en el repositorio.
