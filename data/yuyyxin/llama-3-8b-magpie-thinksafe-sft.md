# Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-SFT

## Resumen

Llama 3 8B Magpie ThinkSafe SFT es un checkpoint de ajuste fino supervisado (SFT) sobre Llama 3 8B, publicado por el usuario Yuyyxin. Se trata de la primera epoca de un proceso de alineamiento de seguridad denominado ThinkSafe, obtenido a partir del modelo base Magpie-Align/Llama-3-8B-Magpie-Align-v0.1, que a su vez deriva del Llama 3 8B original de Meta. El checkpoint corresponde a la primera epoca, en el paso de optimizador 4.808, y se distribuye en precision BF16 completa.

El modelo hereda la arquitectura transformer densa de Llama 3 8B, con 8.030.261.248 parametros y una ventana de contexto de 8.192 tokens segun las especificaciones publicadas de Llama 3. Su proposito declarado es el alineamiento de seguridad mediante SFT, combinando la capacidad instructiva del ajusteMagpie con tecnicas orientadas a la seguridad. La publicacion es reciente (creado y actualizado el 30 de diciembre de 2026) y cuenta con cero descargas y cero likes en el momento de la consulta, por lo que debe considerarse un checkpoint experimental.

La relevancia de este modelo radica en que es un ejemplo de ajuste fino de seguridad sobre un modelo ya alineado, util para investigacion sobre alineamiento y evaluacion de robustez. No obstante, la informacion publicada es muy escasa: no se incluyen resultados de evaluacion, datos de entrenamiento ni detalles sobre la metodologia ThinkSafe, lo que limita su uso directo en produccion sin una validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only densa (familia Llama 3) |
| Parametros totales | 8.030.261.248 (~8,03 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (Llama 3 8B estandar: 8.192 tokens) |
| Tipos de cuantizacion | No disponible en el repositorio principal; el autor indica variantes cuantizadas publicadas en un repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (BF16 completo) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer decoder-only caracteristica de la familia Llama 3, con normalizacion RMSNorm, activacion SwiGLU y atencion de multiples cabezas con RoPE. Los pesos se distribuyen en safetensors en precision BF16, con un tamano total de repositorio de 16,1 GB. El checkpoint corresponde a la primera epoca de un ajuste fino supervisado de seguridad denominado ThinkSafe, ejecutado sobre el modelo Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 en el paso de optimizador 4.808.

La informacion publicada no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas adicionales como RLHF o DPO. El autor indica explicitamente que los registros de entrenamiento, el estado del optimizador y los datos de entrenamiento se omiten. Tampoco se describe en la model card la metodologia ThinkSafe ni el papel de las etiquetas think mencionadas en el nombre del modelo. El unico control de integridad proporcionado es el archivo manifest.json con sumas SHA-256.

## Capacidades

- Generacion de texto en ingles (los idiomas soportados no estan detallados en la informacion disponible).
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama 3 8B y del ajuste Magpie-Align.
- Alineamiento de seguridad como objetivo especifico del ajuste fino ThinkSafe.
- No se documenta soporte de tool calling o function calling en la informacion proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito.
- Compatibilidad con el ecosistema Transformers y llama.cpp por el formato safetensors y la familia Llama 3.

## Casos de uso

- Investigacion sobre alineamiento de seguridad: el checkpoint permite estudiar el efecto del SFT de seguridad sobre un modelo Ya alineado (Magpie-Align), comparando respuestas antes y despues del ajuste en conjuntos de prompts maliciosos.
- Evaluacion de robustez frente a jailbreaks: al ser un modelo especificamente orientado a seguridad, sirve como linea base para medir tasas de rechazo y de cumplimiento en benchmarks de seguridad.
- Fine-tuning posterior con datos propios: al estar en BF16 y en el ecosistema Llama 3, puede utilizarse como punto de partida para ajustes adicionales en dominios especificos manteniendo el alineamiento de seguridad.
- Despliegue experimental en entornos de laboratorio: con 8.030 millones de parametros cabe en una GPU consumer de 24 GB en cuantizacion de 4 bits, lo que facilita pruebas internas de calidad de respuestas.
- Comparacion de metodos de alineamiento: frente a checkpoints de RLHF o DPO, este modelo permite aislar el efecto del SFT de seguridad ThinkSafe en condiciones controladas.
- Generacion de respuestas de referencia en tareas de moderacion: puede utilizarse para producir candidatos de respuesta segura que luego se auditan manualmente en pipelines de anotacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 16 GB de pesos, aproximadamente 18-20 GB de VRAM con overhead de activaciones y cache KV para contextos largos.
- VRAM estimada en cuantizacion de 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 5-6 GB de pesos, alrededor de 7-8 GB de VRAM en total para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para BF16 sin cuantizar con contextos largos; RTX 4090 (24 GB) para BF16 con contextos moderados; RTX 3090 (24 GB) o RTX 4080 (16 GB) para cuantizacion de 8 bits.
- Cabe en GPU consumer: si, en cuantizacion de 4 bits en tarjetas de 8 GB o superiores; en BF16 requiere una GPU de 24 GB como minimo.
- Opciones de despliegue: Transformers, vLLM, TGI, llama.cpp y Ollama (este ultimo requiere convertir los pesos a GGUF); no hay variantes GGUF oficiales en el repositorio principal, aunque el autor publica variantes cuantizadas en un repositorio separado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama 3 8B Magpie ThinkSafe SFT | 8,03 B | No disponible (estandar Llama 3: 8.192) | Sin benchmarks publicados | llama3 | Hugging Face (repositorio del autor) |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 | 8,03 B | 8.192 tokens | Sin datos en esta ficha | llama3 | Hugging Face |
| Meta Llama 3 8B Instruct | 8,03 B | 8.192 tokens | Benchmarks publicados por Meta | llama3 | Hugging Face (repositorio oficial) |
| Llama 3.1 8B Instruct | 8,03 B | 128.000 tokens | Benchmarks publicados por Meta | llama3.1 | Hugging Face (repositorio oficial) |

## Limitaciones y advertencias

- El modelo no incluye resultados de evaluacion publicados; su calidad y su nivel real de seguridad no estan verificados de forma independiente.
- La licencia llama3 (Llama 3 Community License) impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse LICENSE y NOTICE del repositorio antes de cualquier despliegue productivo.
- El autor advierte explicitamente de que se evalue la idoneidad y la seguridad para el uso previsto, lo que sugiere que el checkpoint no esta destinado a produccion sin validacion adicional.
- No se documentan los datos de entrenamiento, lo que impide evaluar sesgos heredados o incorporados durante el SFT.
- Riesgo de alucinacion caracteristico de la familia Llama 3 8B, no cuantificado para este checkpoint.
- No se especifican los idiomas soportados; el modelo base es predominantemente ingles.
- La ventana de contexto no se indica en la informacion proporcionada; se asume la de Llama 3 8B (8.192 tokens), pero no esta confirmada.
- El checkpoint corresponde solo a la primera epoca y al paso 4.808, por lo que puede representar un estado intermedio del entrenamiento.
- Los registros de entrenamiento y el estado del optimizador se omiten, lo que dificulta la reproducibilidad del proceso.
- Cero descargas y cero likes en el momento de la consulta indican una adopcion muy baja y ausencia de validacion comunitaria.

## Enlaces

- Repositorio principal: https://huggingface.co/Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-SFT
- Variantes cuantizadas y manifiestos de evaluacion: https://huggingface.co/Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-SFT-Quantized/tree/main/epoch-1
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1
