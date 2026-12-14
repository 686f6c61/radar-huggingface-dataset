# TSC-pretrain/1.3B-en-bn-tsc

## Resumen

El modelo `TSC-pretrain/1.3B-en-bn-tsc` es un modelo de lenguaje causal de tipo Llama, desarrollado por el proyecto TSC-pretrain, orientado a la generacion de texto en pares de idiomas ingles-bengali (en-bn). Se trata de una revision concreta (paso de entrenamiento 140.000) de una serie de modelos de 1.3B de parametros que explora la tecnica TSC (probablemente *Target-Side Conditioning* o similar, aunque la model card no detalla el acronimo) frente a variantes Baseline y No Prepend.

El modelo cuenta con 1.639.024.640 parametros totales (incluyendo embeddings y cabeza de salida), 24 capas, una ventana de contexto de 2.048 tokens y un vocabulario de 128.256 tokens basado en el tokenizador de Llama 3.2. Los pesos se distribuyen en formato BF16 SafeTensors, lo que facilita su carga con la libreria `transformers`. Es relevante como pieza de investigacion para el estudio de tecnicas de preentrenamiento cross-lingue en idiomas de bajos recursos como el bengali.

La informacion publica disponible es escasa: no se especifican datos de entrenamiento, licencia, benchmarks ni detalles del proceso de alineacion. El repositorio ocupa 45.9 GB, lo que sugiere la presencia de multiples revisiones (checkpoints intermedios) mas alla de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 1.639.024.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 SafeTensors) |
| Idiomas soportados | en, bn |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (BF16) |
| Capas | 24 |
| Tamano de vocabulario | 128.256 |
| Tokenizador | Llama 3.2 |
| Paso de entrenamiento | 140.000 (revision `iter_0140000`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `LlamaForCausalLM`, un transformer decoder-only con 24 capas, 1.639.024.640 parametros totales y un vocabulario de 128.256 tokens heredado del tokenizador de Llama 3.2. La ventana de contexto es de 2.048 tokens. No se dispone de informacion sobre el numero de cabezas de atencion, la dimension oculta ni el uso de tecnicas como GQA o RoPE, mas alla de lo implicito en la arquitectura Llama.

La model card indica que esta revision corresponde al paso de entrenamiento 140.000 de una serie que incluye checkpoints etiquetados desde `iter_0010000` hasta `iter_0140000` en intervalos de 10.000 pasos. El proyecto TSC-pretrain compara tres variantes (Baseline, TSC y No Prepend), lo que sugiere un estudio controlado sobre tecnicas de condicionamiento o prepend durante el preentrenamiento cross-lingue. No se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles y bengali.
- Modelado de lenguaje causal (preentrenamiento base, sin ajuste instructivo documentado).
- Soporte de contexto de 2.048 tokens, adecuado para documentos cortos y conversaciones breves.
- Capacidad multilingue limitada al par en-bn.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.
- No se documenta un modo instructivo ni plantilla de chat; el uso esperado es como modelo base.

## Casos de uso

- Investigacion en preentrenamiento cross-lingue: el checkpoint permite reproducir y comparar la variante TSC frente a Baseline y No Prepend en el mismo paso de entrenamiento (140.000), facilitando estudios controlados sobre tecnicas de condicionamiento en idiomas de bajos recursos.
- Experimentos de continuacion de texto en bengali: util para evaluar la calidad del modelado de lenguaje en bengali con un modelo de 1.3B y contexto de 2.048 tokens, por ejemplo midiendo perplejidad en corpus de noticias o Wikipedia en bengali.
- Fine-tuning posterior para tareas especificas en en-bn: al ser un modelo base con tokenizador Llama 3.2, puede servir como punto de partida para SFT en traduccion, resumen o clasificacion en el par ingles-bengali.
- Generacion de texto en ingles como linea base: permite comparar el rendimiento en ingles frente a modelos de tamano similar y medir el posible olvido catastrofico tras el entrenamiento bilingue.
- Analisis de tokenizacion multilingue: con un vocabulario de 128.256 tokens compartido entre ingles y bengali, el modelo es util para estudiar la eficiencia de tokenizacion y su impacto en la calidad generativa en bengali.
- Evaluacion de checkpoints intermedios: la disponibilidad de revisiones cada 10.000 pasos permite analizar la dinamica de aprendizaje y la aparicion de capacidades cross-lingue a lo largo del entrenamiento.
- Prototipado de bajo coste en entornos de investigacion: con 1.3B de parametros y pesos BF16, el modelo es viable en una unica GPU consumer de gama alta para experimentos de generacion y evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,3 GB solo para pesos (1.639.024.640 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos de 2.048 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM en BF16 (RTX 3060 12 GB, RTX 4070, RTX 4090); A100 o H100 para entrenamiento o fine-tuning.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en BF16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: `transformers` (soporte nativo documentado), y previsiblemente vLLM, TGI, llama.cpp u Ollama si se generan conversiones a GGUF, aunque no se documentan en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSC-pretrain/1.3B-en-bn-tsc | 1.639.024.640 | 2.048 | en, bn | no disponible | Hugging Face |
| Llama 3.2 1B | aproximadamente 1.240 millones | 128.000 | multilingue | Llama 3.2 Community License | Hugging Face |
| Qwen2.5 1.5B | aproximadamente 1.540 millones | 32.768 | multilingue | Apache 2.0 (segun variante) | Hugging Face |
| SmolLM2 1.7B | aproximadamente 1.700 millones | 8.192 | multilingue | Apache 2.0 | Hugging Face |

La comparativa es aproximada: los modelos alternativos son modelos base o instructivos ampliamente documentados, mientras que el modelo TSC-pretrain carece de benchmarks publicados, licencia declarada y detalles de entrenamiento, lo que limita una comparacion cuantitativa rigurosa. Su principal diferenciacion es el enfoque experimental en el par en-bn y la disponibilidad de checkpoints intermedios para investigacion.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Modelo base sin ajuste instructivo documentado: no esta disenado para seguir instrucciones ni para conversacion directa sin fine-tuning.
- Ventana de contexto limitada a 2.048 tokens, inferior a la de modelos contemporaneos de tamano similar.
- Idiomas limitados a ingles y bengali; no se garantiza un comportamiento correcto en otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Riesgo de alucinacion inherente a los modelos de lenguaje base, agravado por la ausencia de datos sobre el corpus de entrenamiento.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos de genero, religion, nacionalidad u otros.
- Repositorio de 45.9 GB: el espacio en disco necesario es elevado si se descargan todas las revisiones.
- El tokenizador depende del par de idiomas en la serie TSC-pretrain; mezclar tokenizadores de distintas familias (Llama 3.2 frente a Llama 2) provoca IDs de token incompatibles.
- No se documenta el significado exacto del acronimo TSC ni la metodologia de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TSC-pretrain/1.3B-en-bn-tsc
- Archivos y revisiones: https://huggingface.co/TSC-pretrain/1.3B-en-bn-tsc/tree/main
- Tokenizador Llama 3.2 de referencia: https://huggingface.co/meta-llama/Llama-3.2-3B
- Tokenizador Llama 2 de referencia: https://huggingface.co/meta-llama/Llama-2-7b-hf
