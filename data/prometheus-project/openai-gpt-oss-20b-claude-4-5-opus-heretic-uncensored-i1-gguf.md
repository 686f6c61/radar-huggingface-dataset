# Prometheus-Project/OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored-i1-GGUF

## Resumen
Este repositorio distribuye cuantizaciones GGUF con imatrix (formato i1) de un modelo derivado de la familia gpt-oss-20B de OpenAI, según la nomenclatura del identificador del repo. El modelo base es `DavidAU/OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored`, un finetune realizado con Unsloth sobre el dataset `TeichAI/claude-4.5-opus-high-reasoning-250x` y posteriormente modificado mediante técnicas de "abliteration" o "heretic" para eliminar mecanismos de rechazo (uncensored).

La ficha corresponde exclusivamente al paquete de cuantizaciones GGUF generado por el usuario `mradermacher`, que ofrece más de veinte variantes de cuantización con distintos niveles de compresión (desde IQ1_M hasta Q6_K), orientadas a ejecución local con llama.cpp y derivados. El repositorio tiene un tamaño total de 306,2 GB, lo que refleja la acumulación de todas las variantes de cuantización.

Por su naturaleza (finetune no oficial, abliterado y cuantizado), debe tratarse como un modelo experimental de comunidad, sin benchmarks publicados ni garantías de calidad equivalentes al modelo original de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de gpt-oss-20B; detalles no disponibles) |
| Parametros totales | No disponible (el nombre indica 20B, no verificado) |
| Parametros activos | No disponible (no se confirma que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 con imatrix: IQ1_M, IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K (también disponibles cuantizaciones estáticas en repo separado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (i1/imatrix) |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde a la familia gpt-oss-20B de OpenAI, aunque la model card no documenta detalles internos (número de capas, dimensiones, tipo de atención, si es denso o MoE). El modelo base de este repositorio es un finetune de DavidAU sobre el checkpoint original, entrenado con Unsloth sobre el dataset `TeichAI/claude-4.5-opus-high-reasoning-250x` (250 ejemplos de razonamiento de alto nivel).

Sobre ese finetune se aplicaron técnicas de "heretic"/"abliteration" para suprimir comportamientos de rechazo. Este repositorio concreto no entrena: solo cuantiza el modelo base con imatrix (calibración ponderada) en formato i1, generando variantes GGUF de distintos tamaños y calidades.

## Capacidades
- Generación de texto conversacional e instructiva en inglés.
- Razonamiento de tipo "high reasoning" heredado del dataset de entrenamiento (Claude 4.5 Opus high reasoning).
- Modo instruct/chat.
- Comportamiento "uncensored"/"abliterated": menor tendencia a rechazar peticiones.
- Capacidades de código y matemáticas: no verificadas ni documentadas en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no documentado.
- Capacidades multilingües: limitadas al inglés según la metadata.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso
- Experimentación con modelos abliterados: evaluar el impacto de la eliminación de rechazos en calidad y seguridad antes de considerar su uso en investigación.
- Ejecución local en equipos con recursos limitados: las variantes IQ2/IQ3 (≈12 GB) permiten cargar un modelo nominalmente de 20B en GPUs de consumo como RTX 3090/4090 con 24 GB.
- Investigación sobre cuantización con imatrix: comparar la calidad de distintas variantes i1 (IQ1_M a Q6_K) para estudiar el trade-off tamaño/calidad.
- Generación de texto en inglés para prototipos de chat o asistentes personales sin restricciones de contenido.
- Fine-tuning posterior: usar las cuantizaciones como referencia o el modelo base en safetensors para ajustes adicionales.
- Benchmarking de despliegues llama.cpp: medir throughput y latencia de distintas cuantizaciones en el mismo hardware.
- Estudio de sesgos y seguridad: analizar cómo el proceso de abliteration afecta a la generación en dominios sensibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: las variantes IQ1/IQ2 rondan 12,1–12,2 GB; IQ3 ≈ 12,2–12,3 GB; Q3_K_M ≈ 13,0 GB; Q3_K_L ≈ 13,4 GB; Q4_1 ≈ 13,5 GB. El resto de variantes (Q4_K_M, Q5, Q6_K) no aparece completo en la información, pero por tamaño típico de un 20B en GGUF se espera que Q4_K_M ronde 12–13 GB y Q6_K en torno a 16–17 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para las cuantizaciones Q4 y superiores; GPUs de 12–16 GB para IQ2/IQ3; A100/H100 solo si se busca servir en producción con contexto largo o batch grande.
- Cabe en GPU de consumo: sí, las variantes IQ2/IQ3/Q4 caben en RTX 3090/4090 y en GPUs de 12 GB con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui (llama.cpp backend), vLLM (soporte GGUF limitado), TGI (no recomendado para GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este repo (gpt-oss-20B abliterado GGUF) | ~20B (no verificado) | no disponible | Apache 2.0 | Finetune comunitario abliterado, solo inglés, sin benchmarks |
| gpt-oss-20B original (OpenAI) | 20B (según nomenclatura) | no disponible | Apache 2.0 (según información pública) | Modelo oficial con benchmarks publicados |
| DavidAU/OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored | ~20B | no disponible | Apache 2.0 | Modelo base en safetensors del que derivan estas cuantizaciones |
| Cuantizaciones estáticas (mradermacher, repo separado) | ~20B | no disponible | Apache 2.0 | Mismas variantes sin imatrix |

## Limitaciones y advertencias
- Alucinación: los finetunes comunitarios y las cuantizaciones agresivas (IQ1/IQ2) incrementan el riesgo de respuestas incoherentes o inventadas.
- Sesgos: el proceso de abliteration puede degradar la calidad general y aumentar la probabilidad de contenido dañino o no deseado.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base es un finetune no oficial de un modelo de OpenAI; conviene revisar las condiciones del modelo original antes de producción.
- Calidad de cuantizaciones extremas: las variantes IQ1_M/IQ1_S están marcadas por el propio autor como "desperate" y de baja calidad.
- Sin benchmarks: no hay métricas publicadas que permitan validar el rendimiento frente al modelo original.
- Repositorio experimental: 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento documentado.
- Tamaño del repo (306,2 GB): requiere descarga selectiva de la variante concreta, no del repositorio completo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Prometheus-Project/OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored-GGUF
- Página de overview de cuantizaciones: https://hf.tst.eu/model#OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
- Guía de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
