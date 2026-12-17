# RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-LoRA

## Resumen

ScarletKc-3.0-Flash-ST-v3.6-LoRA es un adaptador PEFT LoRA de rango 16 publicado por RINMASHIRO sobre el modelo base ScarletKc/ScarletKc-3.0-Flash, fijado a la revisión `285da6f2bc911611fe8e7c8340108943a0381420`. El adaptador añade 16,22 millones de parámetros entrenables distribuidos en 220 matrices, orientados a roleplay, escritura creativa e integración con SillyTavern, con soporte multimodal de entrada (pipeline image-text-to-text).

El modelo base pertenece a la familia Qwen4 MoE y combina proyecciones de atención completa con proyecciones de atención lineal Gated DeltaNet y expertos compartidos de tipo MoE, lo que sugiere una arquitectura híbrida diseñada para contextos largos y eficiencia en inferencia. El adaptador se distribuye como safetensors de PEFT (0,1 GB), con licencia Apache 2.0 y soporte para chino, inglés y japonés.

Su relevancia radica en que demuestra un patrón de ajuste fino ligero y reproducible sobre un modelo MoE híbrido, con versiones derivadas ya publicadas (modelo fusionado en BF16 y cuantizaciones GGUF con imatrix) que facilitan su despliegue tanto en entornos de investigación como en aplicaciones de personajes conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre modelo base Qwen4 MoE con atención completa y atención lineal Gated DeltaNet |
| Parametros totales | 16,22 M parámetros entrenables en el adaptador (r=16, lora_alpha=32, lora_dropout=0.0); parámetros totales del modelo base: no disponible |
| Parametros activos | No disponible (el modelo base es MoE, pero no se especifica el número de parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (publicado en repositorio derivado); BF16 en el modelo fusionado |
| Idiomas soportados | Chino (zh), inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA); GGUF y BF16 en repositorios derivados |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 con `lora_alpha=32` y `lora_dropout=0.0` sobre 220 matrices del modelo base. Los módulos objetivo incluyen las proyecciones de atención completa (`q_proj`, `k_proj`, `v_proj`, `o_proj`), las proyecciones de atención lineal Gated DeltaNet (`in_proj_qkv`, `out_proj`) y las proyecciones de los expertos compartidos del bloque MoE (`mlp.shared_expert.gate_proj`, `up_proj`, `down_proj`). Esta selección indica que el ajuste afecta tanto al mecanismo de atención híbrido como a la ruta de expertos compartidos, lo que es coherente con un objetivo de estilo conversacional y creativo.

La model card menciona la etiqueta `dpo`, lo que sugiere que el entrenamiento del adaptador o del modelo base incorporó optimización directa de preferencias, aunque no se detallan el número de tokens, la composición del dataset ni la configuración de entrenamiento. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia arquitectura híbrida del modelo base (atención lineal Gated DeltaNet combinada con atención completa y MoE).

## Capacidades

- Generación de texto creativo y conversacional, con especial orientación a roleplay y escritura creativa.
- Integración con SillyTavern para aplicaciones de personajes y chats multi-turno.
- Procesamiento multimodal de entrada (pipeline image-text-to-text), heredado del modelo base.
- Soporte multilingüe en chino, inglés y japonés.
- Ajuste fino ligero mediante PEFT LoRA, lo que permite cargar el adaptador sobre el modelo base sin duplicar los pesos completos.
- Capacidades de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible.

## Casos de uso

- Personajes conversacionales en SillyTavern: el adaptador está entrenado específicamente para roleplay y escritura creativa, por lo que puede gestionar diálogos multi-turno con consistencia de personaje en chino, inglés y japonés.
- Investigación en ajuste fino eficiente: sirve como ejemplo reproducible de LoRA de rango 16 sobre un modelo MoE híbrido, con revisión del modelo base fijada para garantizar reproducibilidad.
- Evaluación de técnicas DPO en modelos creativos: la etiqueta `dpo` permite estudiar el efecto de la optimización de preferencias en la calidad narrativa y el estilo de respuesta.
- Despliegue en local con cuantización GGUF: el repositorio derivado con cuantizaciones imatrix facilita ejecutar el modelo fusionado en hardware de consumo mediante llama.cpp u Ollama.
- Generación de contenido narrativo multilingüe: útil para guiones, ficción interactiva y diálogos en los tres idiomas soportados.
- Integración multimodal experimental: al heredar el pipeline image-text-to-text, puede emplearse en prototipos que combinen imagen y texto en contextos conversacionales, aunque no se documentan capacidades visuales específicas del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador por separado; el adaptador pesa 0,1 GB y se carga sobre el modelo base, cuyo tamaño no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la cuantización GGUF elegida en el repositorio derivado.
- Opciones de despliegue: `transformers` + `peft` (según el ejemplo de la model card); GGUF con llama.cpp u Ollama a través del repositorio de cuantizaciones; vLLM y TGI no están documentados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-ST-v3.6-LoRA | 16,22 M entrenables (adaptador) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| ScarletKc-3.0-Flash-ST-v3.6 (fusionado BF16) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| ScarletKc-3.0-Flash-ST-v3.6-GGUF | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| ScarletKc/ScarletKc-3.0-Flash (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de información sobre modelos alternativos de la misma categoría (adaptadores LoRA para roleplay sobre modelos MoE) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar orientado a roleplay y escritura creativa, puede heredar sesgos del modelo base y del dataset de ajuste.
- Riesgo de alucinación: no cuantificado; los modelos creativos ajustados con DPO pueden priorizar estilo sobre precisión factual.
- Limitaciones de contexto o idioma: solo se declaran chino, inglés y japonés; el resto de idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base ScarletKc/ScarletKc-3.0-Flash, que no se detalla en la información disponible.
- El adaptador está estrictamente fijado a la revisión `285da6f2bc911611fe8e7c8340108943a0381420` del modelo base; cargarlo sobre otra revisión puede producir incompatibilidades.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de calidad ni de estabilidad en producción.
- No se documentan requisitos de `trust_remote_code` más allá del ejemplo de carga, que sí lo habilita; esto implica ejecutar código remoto del modelo base.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-LoRA
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Modelo fusionado BF16: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6
- Cuantizaciones GGUF (imatrix): https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-GGUF
