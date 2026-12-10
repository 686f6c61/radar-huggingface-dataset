# zjiayu064/DeepSeek-V2-Lite-BitsMoE-2bit

## Resumen

DeepSeek-V2-Lite-BitsMoE-2bit es una versión cuantizada a 2 bits del modelo DeepSeek-V2-Lite, publicada por el usuario zjiayu064 en Hugging Face. La cuantización se ha realizado con el framework BitsMoE, presentado en el artículo "BitsMoE: Cost-Aware Bit Allocation in Spectral Space for MoE LLM Quantization" (arXiv:2606.00079), desarrollado por investigadores de la Universidad Tecnológica de Nanyang (NTU). El objetivo es reducir de forma drástica la huella de memoria de un modelo Mixture-of-Experts para facilitar su inferencia en hardware modesto.

El modelo base, DeepSeek-V2-Lite, es un transformer MoE de DeepSeek con 15.700 millones de parámetros totales y 2.400 millones de parámetros activos por token, ventana de contexto de 32.000 tokens y licencia propia de DeepSeek. Esta variante cuantizada conserva la arquitectura deepseek_v2 pero almacena los pesos de los expertos en 2 bits, lo que explica que el repositorio ocupe solo 6,6 GB y que el recuento de parámetros en safetensors sea de 2.362 millones (los tensores empaquetados reducen el número de elementos declarados).

La relevancia de esta ficha es doble: por un lado, muestra el estado del arte en cuantización extrema de MoE; por otro, conviene manejarla con cautela, ya que es una publicación de terceros con pocas descargas, sin métricas de calidad publicadas en la model card y con requisitos de código personalizado (trust_remote_code) y kernels específicos del framework BitsMoE.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (deepseek_v2, MLA + DeepSeekMoE) |
| Parámetros totales | 2.362.487.021 (según safetensors del repo cuantizado); el modelo base declara 15,7 B |
| Parámetros activos | 2,4 B por token en el modelo base (no confirmado para la versión cuantizada) |
| Longitud de contexto | 32.000 tokens (heredada del modelo base) |
| Tipos de cuantización | 2 bits solo en expertos (Experts-Only), asignación de bits por coste en espacio espectral |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Licencia DeepSeek (other); el código BitsMoE es licencia NTU solo para uso no comercial |
| Formato de pesos | safetensors con código custom (auto_map, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de DeepSeek-V2-Lite: un transformer decoder-only con atención multi-cabeza latente (MLA), que comprime las claves y valores en una representación latente de baja dimensión para reducir la caché KV, y con capas feed-forward de tipo DeepSeekMoE que combinan expertos compartidos con expertos enrutados por token. El modelo base se entrenó desde cero por DeepSeek con un corpus multilingüe mayoritariamente inglés y chino, seguido de fases de ajuste supervisado y preferencias; la model card del derivado no detalla estos datos.

La innovación de esta variante es el método BitsMoE: en lugar de aplicar una cuantización uniforme, analiza los pesos de los expertos en el espacio espectral (descomposición SVD) y asigna presupuestos de bits según el coste y la sensibilidad de cada componente, aplicando 2 bits únicamente a los expertos. El resultado se sirve con kernels personalizados del repositorio ntuliuteam/BitsMoE, y la model card no documenta ningún proceso de recuperación de precisión (fine-tuning posterior a la cuantización) ni datos de calibración.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline text-generation y compatibilidad con text-generation-inference y endpoints_compatible.
- Razonamiento y conocimiento general heredados del modelo base, aunque degradados por la cuantización a 2 bits de los expertos (no se publican métricas de la degradación).
- Generación de código y matemáticas a nivel básico-intermedio, condicionada a la pérdida de precisión de la cuantización extrema.
- Soporte de tool calling y function calling heredado de la familia DeepSeek-V2, no verificado en esta variante.
- Capacidad multilingüe limitada: la model card declara solo inglés, aunque el modelo base soporta más idiomas.
- Sin visión ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Investigación en cuantización de MoE: sirve como referencia reproducible para comparar el método BitsMoE frente a GPTQ, AWQ o cuantización uniforme a 2 bits en entornos con poca VRAM.
- Despliegue en estaciones de trabajo con una sola GPU de consumo: con 6,6 GB de pesos, cabe en tarjetas de 8-12 GB y permite experimentar con un MoE real sin clúster.
- Prototipado de asistentes conversacionales en inglés: útil para validar flujos de diálogo multi-turno antes de pasar a un modelo mayor, aceptando menor calidad.
- Evaluación de pipelines de inferencia (vLLM, TGI, transformers con trust_remote_code): permite medir latencia y throughput de kernels personalizados en hardware limitado.
- Docencia y demostraciones: ilustra el compromiso entre tamaño, bits por peso y calidad en arquitecturas MoE con atención MLA.
- Pruebas de integración con endpoints compatibles con OpenAI: el tag endpoints_compatible facilita sustituir un backend por este modelo en entornos de test.
- No se recomienda para producción con requisitos de calidad estrictos, atención al cliente real ni generación de código crítica, dada la falta de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el repositorio BitsMoE incluye configuraciones para evaluar MMLU o HellaSwag (`bitsmoe eval --config configs/deepseekv2/eval.yaml`), pero no se aportan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-9 GB con los pesos a 2 bits más caché KV y overhead de activaciones; el repositorio pesa 6,6 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080/4070 Ti (12-16 GB) y A100/H100 para mayor throughput; también válidas L4 o RTX 3090.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más, siempre que se usen los kernels de BitsMoE.
- Opciones de despliegue: transformers con trust_remote_code=True y la CLI bitsmoe (`bitsmoe demo`); el tag text-generation-inference sugiere compatibilidad con TGI, no verificada. No hay GGUF publicado, por lo que llama.cpp u Ollama no son viables sin conversión manual.
- Latencia y throughput: no disponibles; dependen de los kernels personalizados y de la GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V2-Lite-BitsMoE-2bit | 2,36 B declarados (base 15,7 B) | 32.000 | 2 bits en expertos | DeepSeek (other) | Hugging Face, 65 descargas |
| DeepSeek-V2-Lite (original) | 15,7 B totales / 2,4 B activos | 32.000 | BF16 | DeepSeek | Hugging Face, ampliamente usado |
| Qwen1.5-MoE-A2.7B | 14,3 B totales / 2,7 B activos | 32.768 | BF16, GPTQ/AWQ disponibles | Apache 2.0 | Hugging Face |
| Mixtral-8x7B (cuantizado 4 bits) | 46,7 B totales / 12,9 B activos | 32.000 | GPTQ/AWQ 4 bits | Apache 2.0 | Hugging Face |

La ventaja principal de esta variante es el tamaño (6,6 GB frente a más de 30 GB del base en BF16), a costa de una licencia más restrictiva y de la ausencia de métricas de calidad publicadas.

## Limitaciones y advertencias

- La cuantización a 2 bits de los expertos provoca con toda probabilidad una degradación notable de calidad; no hay benchmarks que la cuantifiquen.
- Riesgo alto de alucinación y de errores en matemáticas y código por la pérdida de precisión en los pesos.
- Solo se declara inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Licencia DeepSeek con restricciones de uso comercial; además, el código BitsMoE es de uso no comercial según la licencia NTU, lo que complica un despliegue comercial.
- Requiere trust_remote_code=True y kernels personalizados: riesgo de seguridad y de compatibilidad con versiones futuras de transformers.
- Publicación de terceros con 65 descargas y 0 likes: no hay garantía de mantenimiento ni de reproducibilidad.
- El recuento de parámetros en safetensors (2,36 B) no coincide con el del modelo base (15,7 B) por el empaquetado de pesos; conviene verificar la integridad antes de usarlo.
- No hay formato GGUF ni soporte en llama.cpp u Ollama; el despliegue está atado al ecosistema BitsMoE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zjiayu064/DeepSeek-V2-Lite-BitsMoE-2bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite
- Artículo BitsMoE: https://arxiv.org/abs/2606.00079
- Página del paper en Hugging Face: https://huggingface.co/papers/2606.00079
- Repositorio de código: https://github.com/ntuliuteam/BitsMoE
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite/blob/main/LICENSE
