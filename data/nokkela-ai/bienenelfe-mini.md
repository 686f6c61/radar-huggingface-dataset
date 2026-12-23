# nokkela-ai/Bienenelfe-Mini

## Resumen

Bienenelfe-Mini es un modelo de lenguaje de tipo mixtura de expertos (MoE) desarrollado por Aleph Alpha Research GmbH, publicado en diciembre de 2026 y redistribuido en este repositorio como fork cuantizado en FP8 por nokkela-ai. Con 11,9B de parámetros totales y solo 0,65B activos por token, es el miembro más pequeño de la familia Bienenelfe, diseñado específicamente para investigación académica sobre modelos dispersos.

Su relevancia radica en que pocos modelos MoE abiertos caben en presupuestos de cómputo académicos. Bienenelfe-Mini replica la arquitectura de Bienenelfe 1 reduciendo la anchura en un factor de ~2,5, lo que permite entrenar, afinar y sondear un MoE real. Soporta alemán e inglés, dispone de una ventana de contexto nativa de 262.144 tokens (ampliable a 1.048.576), modo de razonamiento y tool calling.

El autor advierte explícitamente de que no está pensado para producción ni para integración en sistemas de IA, sino como modelo proxy de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer) |
| Parametros totales | 11.924.513.024 (11,9B) |
| Parametros activos | 645.767.424 (0,65B) por token |
| Longitud de contexto | 262.144 tokens nativos, hasta 1.048.576; se recomienda ≤262.144 en tareas complejas |
| Tipos de cuantizacion | FP8 (checkpoint principal), BF16 (ramas `rl-step*-bf16` y `rl-opd-step*-bf16`), GGUF disponible en el repositorio original |
| Idiomas soportados | Alemán, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería vllm) |
| Capas MoE | 50 capas, 384 expertos enrutados, 6 seleccionados por token, 1 experto compartido |
| Atención | 4:1 sliding-window a atención completa |
| Modo razonamiento | Sí (etiquetas think) |
| Tool calling | Sí |
| Corte de conocimiento | 18 de junio de 2026 (EN y DE) |
| Fecha de publicación | 12 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 50 capas, 384 expertos enrutados de los que se seleccionan 6 por token más 1 experto compartido, y una proporción 4:1 entre atención de ventana deslizante y atención completa. Se entrenó con el optimizador Muon. La arquitectura es idéntica a la de Bienenelfe 1 pero con una anchura reducida en un factor de ~2,5, con tasa de aprendizaje y tamaño de lote ajustados.

El preentrenamiento se realizó desde cero con 10T tokens, seguido de 2T tokens de mid-training y 100B tokens de contexto largo. El postentrenamiento usó una mezcla SFT bilingüe filtrada que combina datasets de código abierto y datos sintéticos, y una fase de RL con entornos que cubren razonamiento, agentes e instrucciones. El cómputo total declarado es de 5,05×10²² FLOPs para todas las fases del modelo, y 1,85×10²³ FLOPs si se incluye la generación de datos sintéticos. El postentrenamiento de Mini emplea una versión actualizada de la receta de Bienenelfe 1.1 a menor escala: SFT más corto, mitad de tamaño de lote y de contexto en RL, y más pasos de RL.

## Capacidades

- Generación de texto conversacional en alemán e inglés.
- Modo de razonamiento explícito mediante etiquetas think.
- Tool calling y function calling.
- Razonamiento multi-paso y flujos de tipo agente.
- Generación de código y asistencia técnica.
- Razonamiento matemático y tareas de instrucciones complejas.
- Recuperación aumentada (RAG) con ventanas de contexto muy largas.
- Capacidad de extrapolación a contextos de hasta 1.048.576 tokens.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Investigación sobre modelos MoE: servir el modelo en FP8 con vLLM para estudiar dinámicas de enrutamiento de expertos, activaciones por capa o efectos de la cuantización, con un coste de cómputo asumible en un entorno académico.
- Afinamiento y sondaje (probing): gracias a sus 0,65B parámetros activos, es viable hacer fine-tuning con LoRA o sondear representaciones internas en una sola GPU A100 o H100 sin necesidad de infraestructura de clúster.
- Modelo proxy para experimentos de RL: permite iterar sobre recetas de RL, recompensas y entornos de agentes antes de escalar a Bienenelfe 1.1, reduciendo el coste de cada experimento.
- Evaluación de tool calling y agentes: las ramas intermedias de RL (`rl-step<step>-bf16`, `rl-opd-step<step>-bf16`) permiten medir la evolución de capacidades agénticas cada 500 pasos.
- RAG bilingüe alemán-inglés: su contexto nativo de 262.144 tokens permite alimentar documentos extensos completos sin troceado agresivo, útil para prototipos de búsqueda documental en entornos de habla alemana.
- Reproducción de recetas de entrenamiento: al publicarse checkpoints base, SFT y RL por separado, permite estudiar cada etapa de forma aislada y comparar configuraciones.
- Análisis de cuantización FP8 frente a BF16: el repositorio ofrece el mismo modelo en ambos formatos, lo que facilita medir la degradación de calidad introducida por FP8 en tareas de razonamiento y código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card original indica explícitamente que el modelo "no hace afirmaciones de frontera" y no incluye tablas comparativas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM para FP8: ~12,2 GB de pesos, requiere una GPU con soporte nativo FP8 (H100, B200). El repositorio ocupa 12,2 GB.
- VRAM para BF16: ~23,8 GB de pesos, cabe en una A100 de 40 GB o 80 GB. En GPUs sin FP8 (por ejemplo A100) se recomienda la rama `rl-step2000-bf16`.
- GPUs recomendadas: H100 o B200 para FP8; A100 para BF16. Con cuantización GGUF (disponible en el repositorio original de Aleph Alpha) podría ejecutarse en GPUs de consumo, aunque no se especifican requisitos concretos para esos formatos.
- Despliegue: el repositorio está etiquetado con la librería vllm y la model card indica que requiere el paquete `aleph-alpha-inference`. El modelo original ofrece además una versión GGUF, lo que habilita llama.cpp u Ollama.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bienenelfe-Mini | 11,9B / 0,65B | 262.144 (hasta 1.048.576) | Apache 2.0 | Hugging Face, FP8 y BF16, GGUF en el original |
| Bienenelfe 1.1 (Aleph Alpha) | No disponible | No disponible | No disponible | Hugging Face (modelo de referencia de la familia) |
| Alternativas MoE de tamaño comparable | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Uso restringido: la model card declara explícitamente que el modelo no está destinado a integración en sistemas de IA, ni a uso en producción, ni a ningún tipo de despliegue. Es un modelo de investigación.
- Cobertura lingüística limitada a alemán e inglés; no se garantiza calidad en otros idiomas.
- Riesgo de alucinación propio de un modelo de 0,65B parámetros activos, especialmente en tareas de conocimiento factual.
- Aunque soporta hasta 1.048.576 tokens, el propio autor recomienda no superar 262.144 en tareas complejas.
- El checkpoint principal está en FP8; en GPUs sin soporte nativo FP8 hay que usar las ramas BF16, que duplican el uso de memoria (~23,8 GB).
- Requiere el paquete propietario `aleph-alpha-inference` para servirse con vLLM, lo que añade una dependencia específica.
- Es un fork redistribuido por nokkela-ai (70 descargas, 0 likes en el momento de la consulta); conviene verificar la integridad frente al repositorio original de Aleph Alpha.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero la propia model card desaconseja el uso en producción por motivos de calidad y responsabilidad.

## Enlaces

- Repositorio del fork: https://huggingface.co/nokkela-ai/Bienenelfe-Mini
- Modelo original: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Checkpoint base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-Base
- Checkpoint SFT: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-SFT
- Versión GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-GGUF
- Bienenelfe 1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1
- Bienenelfe 1.1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Blog post: https://aleph-alpha.com/en/blog/bienenelfe-mini/
- Informe técnico: https://aleph-alpha.com/downloads/bienenelfe_mini_-_tech_report.pdf
- Guía de uso responsable: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini/blob/main/RESPONSIBLE_USE.md
- Código de práctica GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Referencias arXiv citadas en los tags: arXiv:2512.11614 y arXiv:2601.17858
