# turkishai/Mihenk-LLM-v2-35B-A3B-Turkish-Financial-Model

## Resumen

Mihenk-LLM v2 35B-A3B Turkish Financial Model es un ajuste fino (SFT con LoRA posteriormente fusionado) del modelo base Qwen/Qwen3.6-35B-A3B, orientado a razonamiento financiero en turco: interpretación de estados financieros de empresas cotizadas en la Bolsa de Estambul (BIST), análisis de criptoactivos, gestión de riesgo de cartera y generación de respuestas financieras seguras. Lo publica el usuario turkishai; según la model card, esta copia conserva los pesos del trabajo original de AlicanKiraz0.

El modelo sigue la línea de la versión anterior, Mihenk-LLM 14B (basada en Qwen3-14B), y se traslada a una arquitectura MoE de aproximadamente 35 000 millones de parámetros totales y unos 3000 millones activos, lo que reduce el coste de inferencia frente a un modelo denso del mismo orden. Su relevancia actual radica en que cubre un nicho poco atendido por los modelos generalistas: terminología financiera turca, normas contables locales y el límite entre explicación financiera y consejo de inversión personalizado.

La licencia Apache 2.0 facilita su adopción en entornos comerciales, siempre que se respeten los avisos de atribución y el descargo de responsabilidad (no es asesoramiento financiero). El repositorio ocupa 69,3 GB y declara compatibilidad con el ecosistema transformers y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen3_5_moe_text, base Qwen3.6-35B-A3B) |
| Parametros totales | 35B (según nomenclatura y model card) |
| Parametros activos | ~3B (según model card: "yaklaşık 3B aktif parametreli") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se listan cuantizaciones GGUF/GPTQ/AWQ en la información) |
| Idiomas soportados | tr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (merged) |

## Arquitectura y entrenamiento

Se trata de un modelo de mezcla de expertos (MoE) derivado de Qwen/Qwen3.6-35B-A3B, con 35B parámetros totales y aproximadamente 3B activos, según indica la model card. El proceso de especialización consistió en SFT con adaptadores LoRA sobre el modelo base y la posterior fusión ("merged") de los adaptadores en los pesos finales, de modo que la inferencia se realiza sobre un único modelo combinado sin necesidad de cargar el adaptador por separado.

La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset (se limita a etiquetar `datasets: custom`). Sí menciona un "küçük ölçekli A/B judge smoke test" comparando el modelo fusionado con el base Qwen3.6-35B-A3B, en el que se observaron mejoras en razonamiento financiero en turco, análisis de flujos de caja BIST, planes de riesgo de cartera, seguridad financiera y validez de formato (100% en el smoke test). No se reporta uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento financiero específicamente en turco, con términos financieros turcos y globales.
- Interpretación de estados financieros (balance, cuenta de resultados, flujos de efectivo) y de relación entre partidas.
- Análisis de criptoactivos y macroeconomía (halving, liquidez, tipos de interés, índice dólar, apetito de riesgo).
- Gestión de riesgo: riesgo cambiario, concentración sectorial, apalancamiento, diversificación de cartera, lógica de cobertura y análisis de escenarios.
- Disciplina de formato: tablas, listas, respuestas estructuradas y explicaciones financieras cortas o largas.
- Restricción explícita de seguridad financiera: evita recomendaciones de inversión personalizadas, comportamientos manipulativos y promesas de rentabilidad.
- Soporte bilingüe tr/en, con foco principal en turco.
- Capacidad de razonamiento multi-paso (heredada del base), aunque la model card no confirma explícitamente tool calling ni uso de agentes.

## Casos de uso

- Educación financiera en turco: explicar conceptos como margen de beneficio neto, flujo de caja operativo o rotación de inventario a usuarios no expertos, manteniendo terminología correcta y evitando dar recomendaciones personalizadas.
- Análisis de estados financieros publicados por empresas BIST: el modelo puede recibir un informe trimestral en texto y descomponer la evolución de márgenes, apalancamiento y calidad de beneficios en formato tabular.
- Análisis de criptoactivos con enfoque en fundamentales: ofrecer explicaciones sobre ciclos de halving, oferta-demanda y liquidez sin caer en promesas de rendimiento.
- Planes de gestión de riesgo de cartera para gestores o analistas junior: generar escenarios (riesgo cambiario, concentración sectorial, apalancamiento) y proponer acciones de cobertura o diversificación en formato estructurado.
- Asistentes internos de cumplimiento: detectar cuándo una consulta pide "consejo de inversión personalizado" y responder con límites explícitos, gracias al entrenamiento en seguridad financiera.
- Generación de resúmenes ejecutivos o memorandos financieros en turco con formato consistente (listas, tablas comparativas entre periodos), útil para departamentos de análisis o prensa financiera.
- Chatbots de atención al cliente en apps de brokerage o banca minorista para preguntas sobre conceptos del mercado, siempre acotadas a explicación y sin asesoramiento personalizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un smoke test interno A/B frente a Qwen3.6-35B-A3B con observaciones cualitativas y una métrica de validez de formato del 100 %, pero no aporta cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: para un MoE de 35B totales con ~3B activos, la carga completa en bf16 requiere del orden de 70 GB de VRAM (coherente con los 69,3 GB del repositorio); en int8 bajaría a ~35 GB, y en int4 a ~18-20 GB. En la información disponible no se listan cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16; GPUs de 24-48 GB para cuantización int4/int8 (por ejemplo RTX 4090, RTX 6000 Ada o A6000) solo con cuantizaciones, dado que el formato oficial entregado es safetensors sin cuantizar.
- Cabe en GPU de consumo: en bf16 no; en int4 es posible en tarjetas con 24 GB si se dispone o genera la cuantización.
- Opciones de despliegue: transformers (soporte confirmado por span/etiquetas), vLLM/TGI compatibles con arquitecturas Qwen MoE; llama.cpp/Ollama no están listados oficialmente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mihenk-LLM v2 35B-A3B (este) | 35B totales / ~3B activos | No disponible | Financiero turco (BIST, cripto, riesgo) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | No disponible en la información | Propósito general multilingüe | Según el modelo base (no confirmado aquí) | Hugging Face |
| Mihenk-LLM v1 14B (Qwen3-14B base) | 14B densos | No disponible | Financiero turco, primera generación | Según model card no disponible | Hugging Face |
| AlicanKiraz0/Mihenk-LLM-v2-35B-A3B-Turkish-Financial-Model | 35B totales / ~3B activos | No disponible | Mismos pesos originales | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es asesoramiento financiero: la propia model card advierte que las respuestas no deben usarse para decisiones de compra-venta, interpretación fiscal o decisiones de cartera sin consultar a profesionales licenciados y fuentes oficiales.
- Riesgo de alucinación en datos numéricos y hechos de mercado (precios, balances actuales, cifras de empresas): el modelo no está conectado a datos en tiempo real y puede inventar cifras si el usuario no las aporta.
- Especialización estrecha: fuera del dominio financiero turco, el rendimiento esperable es el del modelo base Qwen3.6-35B-A3B, y el ajuste puede degradar ligeramente capacidades generales no evaluadas.
- Soporte bilingüe limitado a tr/en; otros idiomas no están garantizados.
- No se han publicado benchmarks formales ni evaluación reproducible; la única señal de calidad es un smoke test interno frente al base.
- La model card no especifica la longitud de contexto, las cuantizaciones soportadas ni el dataset de entrenamiento, lo que dificulta planificar despliegues en producción.
- Los datos de entrenamiento son "custom" sin más detalle, lo que limita la auditoría de sesgos y de posibles datos contaminantes.
- El modelo es una copia de pesos de un tercero (AlicanKiraz0); para atribución debe referenciarse el trabajo original.
- Licencia Apache 2.0: uso comercial permitido con atribución y aviso de cambios; conviene revisar también la licencia del modelo base Qwen3.6-35B-A3B antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/Mihenk-LLM-v2-35B-A3B-Turkish-Financial-Model
- Modelo original de pesos: https://huggingface.co/AlicanKiraz0/Mihenk-LLM-v2-35B-A3B-Turkish-Financial-Model
- Revisión concreta de pesos: https://huggingface.co/AlicanKiraz0/Mihenk-LLM-v2-35B-A3B-Turkish-Financial-Model/tree/16cdfb37fb523d404c1d01d6667521b72f014f3c
- Tarjeta de prueba: https://turkishai-blog.static.hf.space/kartlar/mihenk-llm-v2-35b-a3b-turkish-financial-model.html
- Blog con el post relacionado: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Catalogo de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Dataset mencionado: https://huggingface.co/datasets/umarigan/turkiye_finance_qa
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
