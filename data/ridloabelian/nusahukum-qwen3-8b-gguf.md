# ridloabelian/nusahukum-qwen3-8b-gguf

## Resumen

NusaHukum-8B v1.0 (GGUF) es la distribucion cuantizada en formato GGUF del modelo NusaHukum-8B v1.0, un ajuste fino de Qwen/Qwen3-8B orientado al dominio legal indonesio. Lo desarrolla Ridlo Abelian y forma parte del conjunto NusaStack v2.4 y del benchmark NusaBench 1.0, descritos en el informe tecnico arXiv:2612.31735. El modelo base se complementa con el adaptador LoRA ridloabelian/nusahukum-qwen3-8b-lora, y esta version GGUF se ha convertido con llama.cpp (release b13097) para su uso en Ollama y llama.cpp.

El problema que aborda es la adaptacion de un modelo generalista de 8.000 millones de parametros al razonamiento juridico en bahasa indonesia, un dominio con terminologia y estructura normativa especificas. Segun la model card, el ajuste eleva la precision en conclusiones legales exactas del 37,50% al 68,61% en un conjunto de evaluacion no visto de 360 casos, y la tasa de abstención ante pasal falsos del 76,67% al 88,33% (n = 60). Tambien corrige la pureza de razonamiento en indonesio (de 0,00% a 99,72%) y la tasa de inclusion de avisos legales (de 35,28% a 99,72%).

Su relevancia inmediata es practica: ofrece una via de despliegue local en una sola GPU de consumo mediante un archivo Q4_K_M de 4,68 GB, con licencia Apache 2.0 y soporte directo en Ollama en un solo comando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3-8B (arquitectura exacta no detallada en la informacion disponible) |
| Parametros totales | 8B (heredados de Qwen/Qwen3-8B; recuento sin verificar segun la plataforma) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo fusionado) y F16 (adaptador LoRA) |
| Idiomas soportados | Indonesio (etiqueta `indonesian`); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp release b13097); incluye Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parametros, y se especializa mediante un adaptador LoRA (ridloabelian/nusahukum-qwen3-8b-lora) entrenado para el dominio legal indonesio. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion principal del repositorio es de distribucion mas que de arquitectura: se publica un modelo fusionado cuantizado en Q4_K_M (4,68 GB) junto con el adaptador LoRA en F16 (166,5 MB) y un Modelfile de Ollama, todo convertido con llama.cpp release b13097. El ajuste se evalua en NusaBench 1.0, un benchmark descrito por el autor como de fuga cero (zero-leakage), con metricas especificas de dominio legal: precision de conclusion legal, abstención ante citas falsas de articulos (pasal), pureza de razonamiento en indonesio y tasa de avisos legales.

## Capacidades

- Generacion de texto en bahasa indonesia con enfasis en dominio legal.
- Razonamiento juridico: identificacion de conclusiones legales y citas de articulos (pasal).
- Mecanismo de abstención ante referencias normativas falsas o inexistentes (fake-pasal), segun la evaluacion del autor.
- Inclusión sistematica de avisos legales (legal disclaimer) en las respuestas, con una tasa reportada del 99,72%.
- Razonamiento en indonesio con pureza reportada del 99,72% (sin deriva a otros idiomas).
- Capacidades heredadas de Qwen3-8B (generacion general, codigo, matematicas, etiquetas think) no verificadas especificamente en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara indonesio; el resto no disponible.

## Casos de uso

- Asistencia juridica preliminar en indonesio: el modelo puede redactar explicaciones sobre conceptos legales y articular respuestas con avisos legales automaticos, gracias a la tasa de disclaimer del 99,72% reportada.
- Deteccion de citas normativas falsas: su entrenamiento especifico en abstención ante pasal inexistentes (88,33% de precision en el conjunto de evaluacion) lo hace adecuado como primera capa de filtrado en herramientas de consulta legal.
- Despliegue local en estaciones de trabajo: el archivo Q4_K_M de 4,68 GB permite ejecutar el modelo en GPU de consumo mediante Ollama con un solo comando, sin infraestructura en la nube.
- Integracion en pipelines de atencion al ciudadano: puede servir como backend de chatbots de orientacion legal en bahasa indonesia, manteniendo el idioma de razonamiento en indonesio (99,72% de pureza reportada).
- Generacion de borradores de documentos legales: util como asistente de redaccion para textos administrativos o contractuales en indonesio, con revision humana posterior.
- Evaluacion comparativa de modelos legales: al publicarse junto a NusaBench 1.0 y el informe arXiv, sirve como referencia reproducible para medir ajustes de dominio legal en indonesio.
- Prototipado de investigacion en ajuste fino: el adaptador LoRA F16 (166,5 MB) permite estudiar o reutilizar el ajuste sobre Qwen3-8B sin partir del modelo fusionado.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de evaluacion no visto (n = 360; subconjunto de fake-pasal y abstención con n = 60), comparando el modelo base con el ajuste:

| Metrica | Qwen3-8B base | NusaHukum-8B v1.0 |
|---|---:|---:|
| Exact Legal Conclusion Acc | 37,50% | 68,61% |
| Fake-Pasal & Abstention Acc (n = 60) | 76,67% | 88,33% |
| Bahasa Indonesia Reasoning Purity | 0,00% | 99,72% |
| Legal Disclaimer Rate | 35,28% | 99,72% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M (archivo de 4,68 GB mas overhead de contexto y KV cache); el tamano exacto de contexto no esta disponible.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para Q4_K_M; para el adaptador LoRA F16 sobre Qwen3-8B en precision completa se requeriria hardware de mayor gama (no cuantificado en la informacion disponible).
- Cabe en GPU de consumo: si, en tarjetas con al menos 6 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090) usando el archivo Q4_K_M.
- Opciones de despliegue: Ollama (incluye Modelfile y comando de un solo paso), llama.cpp (formato nativo GGUF, conversion con release b13097).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaHukum-8B v1.0 (GGUF) | 8B | No disponible | Legal indonesio (ajuste de Qwen3-8B) | Apache 2.0 | GGUF + LoRA F16 + Modelfile Ollama |
| Qwen/Qwen3-8B (base) | 8B | No disponible en esta ficha | Generalista multilingue | Apache 2.0 | Pesos originales en Hugging Face |
| Otros modelos legales en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa con alternativas especializadas en legal indonesio no esta disponible en la informacion proporcionada. Frente a su modelo base Qwen3-8B, la diferencia medible son las cuatro metricas de dominio reportadas en la seccion de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un ajuste sobre un corpus legal indonesio, cabe esperar sesgo hacia el marco normativo de Indonesia.
- Riesgo de alucinacion: aunque el modelo mejora la abstención ante pasal falsos (88,33%), sigue cometiendo errores en un 11,67% de los casos evaluados y la precision de conclusion legal exacta es del 68,61%, por lo que no es apto para asesoramiento legal sin supervision humana.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; solo se declara soporte de indonesio, sin datos sobre otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-8B y del adaptador LoRA en sus repositorios originales.
- Caveats para produccion: las metricas provienen de un benchmark propio del autor (NusaBench 1.0) con n = 360 (y n = 60 en el subconjunto de abstención), sin validacion independiente; el recuento de parametros figura como no verificado en la plataforma; la fecha de creacion del repositorio (2026-12-10) y el identificador arXiv deben contrastarse antes de citar el trabajo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-lora
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
