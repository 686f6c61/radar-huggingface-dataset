# Thox-ai/thox-wave-8b-unleashed

## Resumen

`thox-wave-8b-unleashed` es un adaptador LoRA de rango 8 y alpha 16 publicado por Thox-ai sobre el modelo base `cognitivecomputations/dolphin-2.9-llama3-8b`, una variante de Llama 3 de 8.000 millones de parametros afinada por la comunidad. El adaptador se distribuye en formato PEFT/safetensors y actua como fuente de fusion para la version cuantizada en GGUF `Thox-ai/ThoxWave-8B-Unleashed-GGUF`.

El modelo resuelve un caso de uso muy acotado: servir de base para builds internos de la familia "Wave Unleashed" de Thox.ai, con un ajuste SFT sobre un modelo base con comportamiento de rechazo reducido. No es un asistente alineado para uso publico y la propia model card advierte de que no debe desplegarse de cara al usuario final sin una capa de seguridad.

Su relevancia es limitada fuera del ecosistema Thox: el repositorio tiene 4 descargas y 0 likes, no publica resultados de evaluacion y su licencia hereda las restricciones de la Llama 3 Community License. Resulta util unicamente como referencia tecnica de un adaptador LoRA pequeno (0,4 GB de repositorio) sobre un backbone Llama 3 de 8B con ventana de contexto de 8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con adaptador LoRA (rango 8, alpha 16) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,4 GB en el repositorio |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card; el base Llama 3 8B soporta 8.192 tokens |
| Tipos de cuantizacion | no disponible para el adaptador; existe una build GGUF del modelo fusionado |
| Idiomas soportados | en |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF en el repositorio fusionado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `cognitivecomputations/dolphin-2.9-llama3-8b`, un modelo Llama 3 de 8B afinado por la comunidad con un dataset orientado a reducir el comportamiento de rechazo. El adaptador en si es un LoRA de rango 8 y alpha 16 entrenado mediante SFT (supervised fine-tuning), segun las etiquetas del repositorio. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La unica innovacion tecnica documentada es el propio flujo de publicacion: el adaptador actua como fuente de fusion para la build GGUF `ThoxWave-8B-Unleashed-GGUF`. La model card no describe tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML (`<|im_start|>system`, `<|im_start|>user`, `<|im_start|>assistant`).
- Ajuste SFT orientado a reducir rechazos heredado del modelo base Dolphin.
- Capacidad de fusion con el base para producir pesos completos y builds GGUF.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta razonamiento multi-paso, modo thinking, vision ni audio.
- Capacidades multilingues: solo ingles segun el campo `language`.

## Casos de uso

- Evaluacion interna de adaptadores LoRA: el repositorio sirve para reproducir el pipeline de carga con PEFT (`PeftModel.from_pretrained`) y medir el efecto del ajuste sobre el base Dolphin.
- Fuente de fusion para builds GGUF: su proposito declarado es generar `ThoxWave-8B-Unleashed-GGUF`, de modo que se usaria como paso intermedio en una pipeline de cuantizacion y empaquetado.
- Investigacion sobre comportamiento de rechazo: al partir de un base con rechazos reducidos, permite estudiar como un SFT de bajo rango modifica la tasa de negativas en dominios concretos.
- Banco de pruebas de capas de seguridad: la propia model card lo plantea como entrada para validar guardrails de THOX antes de cualquier despliegue, midiendo cuanto filtra la capa de seguridad sobre un modelo no alineado.
- Prototipado de plantillas ChatML: util para verificar la integracion de la plantilla de chat en servidores de inferencia (vLLM, TGI) antes de pasar a un modelo mayor.
- Referencia de hiperparametros LoRA: rango 8 y alpha 16 sobre un Llama 3 8B sirven como punto de partida documentado para experimentos de ajuste con recursos limitados.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni cualquier escenario de cara al usuario final sin capa de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay ningun resultado de THOX GATE49 publicado para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia con el base en FP16: aproximadamente 16 GB; en cuantizacion 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB.
- El adaptador LoRA en si ocupa 0,4 GB y se suma a la huella del base al cargarse con PEFT.
- GPU recomendadas para FP16: A100 40GB, H100, L40S o dos RTX 4090. Para cuantizacion 4 bits cabe en una RTX 4090, RTX 3090 o incluso una RTX 4070 Ti de 12 GB.
- Cabe en GPU de consumo en cuantizacion 4 u 8 bits; en FP16 requiere GPU profesional o consumer de 24 GB con margen ajustado.
- Opciones de despliegue: transformers + PEFT para el adaptador; llama.cpp, Ollama o vLLM sobre la build GGUF fusionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| thox-wave-8b-unleashed | 8B (LoRA sobre Llama 3 8B) | no disponible (base: 8.192) | llama3 | PEFT/safetensors | Publico en HF, 4 descargas |
| cognitivecomputations/dolphin-2.9-llama3-8b | 8B | 8.192 | llama3 | safetensors, GGUF | Publico en HF, ampliamente usado |
| Meta Llama 3 8B Instruct | 8B | 8.192 | llama3 | safetensors, GGUF | Publico en HF |
| Mistral 7B Instruct | 7B | 32.768 | Apache 2.0 | safetensors, GGUF | Publico en HF |

Frente a Dolphin 2.9, este adaptador anade un SFT de bajo rango sin evaluacion publicada; frente a Llama 3 8B Instruct, carece de alineacion de seguridad; frente a Mistral 7B Instruct, ofrece menos contexto y una licencia mas restrictiva.

## Limitaciones y advertencias

- Comportamiento de rechazo reducido heredado del base Dolphin: las salidas requieren filtrado en cualquier uso de cara al usuario.
- La model card prohibe explicitamente el despliegue a usuarios finales sin capa de seguridad y guardrails de THOX.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas (GATE49 ausente).
- Solo ingles; sin soporte multilingue documentado.
- Licencia Llama 3 Community License: restricciones de uso comercial, obligacion de incluir aviso "Built with Meta Llama 3" y cumplimiento de la politica de uso aceptable de Meta.
- Sin datos de contexto, cuantizacion ni rendimiento propios del adaptador.
- Repositorio con 4 descargas y 0 likes: sin validacion de la comunidad ni mantenimiento demostrado.
- La model card contiene una nota de visibilidad que indica que el texto original describia el repositorio como interno; las condiciones de uso y la licencia siguen aplicando.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/thox-wave-8b-unleashed
- Build GGUF fusionada: https://huggingface.co/Thox-ai/ThoxWave-8B-Unleashed-GGUF
- Modelo base: https://huggingface.co/cognitivecomputations/dolphin-2.9-llama3-8b
- Licencia Llama 3: https://llama.meta.com/llama3/license/
