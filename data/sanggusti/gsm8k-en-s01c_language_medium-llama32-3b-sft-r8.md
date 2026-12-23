# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r8

## Resumen

`gsm8k-en-s01c_language_medium-llama32-3b-sft-r8` es un checkpoint de ajuste fino (SFT con LoRA) publicado por el usuario sanggusti sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Forma parte de un estudio denominado native-preference-tuning (configuración de serie `s01c_language_medium`, semilla 88) orientado a evaluar el efecto del ajuste supervisado con datos de GSM8K en inglés sobre el rendimiento aritmético en inglés y su transferencia a idiomas de bajos recursos (indonesio, javanés, minangkabau y sundanés).

El modelo es, por tanto, un artefacto de investigación más que un modelo de producción: se entrena sobre 914 filas del dataset `sanggusti/gsm8k-en-rft` durante 3 épocas con LoRA de rango 16 sobre todos los módulos lineales. Su relevancia radica en documentar de forma reproducible cómo un ajuste fino en inglés afecta a la capacidad de resolución de problemas matemáticos en otros idiomas, con métricas acompañadas de intervalos de confianza de Wilson.

El repositorio ocupa 6,5 GB y se distribuye en formato safetensors compatible con `transformers` y con endpoints de text-generation-inference. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajustado con LoRA |
| Parametros totales | 3B (heredados del modelo base `meta-llama/Llama-3.2-3B-Instruct`; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B-Instruct soporta 128K tokens, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | Ingles declarado en la model card (`language: [en]`); evaluado tambien en indonesio (id), javanes (jv), minangkabau (min) y sundanes (su) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.000 millones de parámetros con atención causal estándar. Sobre él se aplica un ajuste supervisado (SFT) con LoRA de rango 16, `lora_alpha` 32 y `lora_dropout` 0,05, con módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` (todos los lineales). El entrenamiento usa `batch_size` 4, tasa de aprendizaje 2e-4 con scheduler coseno (0,5 ciclos), `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0, 3 épocas y `train_on_inputs=True`.

Los datos provienen del dataset `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con 914 filas y cobertura 0,914. El método se etiqueta como RFT-SFT (rejection fine-tuning seguido de SFT) dentro de un estudio de preference tuning nativo. No se documentan detalles sobre el proceso de generación de las trayectorias de RFT, la composición completa del dataset ni el uso de RLHF o DPO en esta fase concreta.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Resolución de problemas matemáticos de primaria (GSM8K), con una precisión del 74,98 % en inglés según la evaluación del autor.
- Razonamiento aritmético multilingüe parcial: 59,97 % en indonesio, 21,83 % en javanés, 27,07 % en minangkabau y 26,23 % en sundanés, siempre con el ancla de evaluación en inglés.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (tags `conversational`).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) más allá de lo heredado del modelo base.

## Casos de uso

- Investigación sobre transferencia lingüística: el checkpoint sirve como punto de comparación reproducible para medir cómo el ajuste fino en inglés afecta al rendimiento matemático en idiomas de bajos recursos, gracias a las métricas con intervalos de Wilson publicadas.
- Evaluación de métodos de preference tuning: útil para replicar el estudio `s01c_language_medium` y comparar configuraciones de LoRA (rango, alpha, módulos objetivo) sobre el mismo modelo base.
- Generación de soluciones paso a paso a problemas de aritmética escolar en inglés: el modelo puede resolver problemas de GSM8K con una precisión cercana al 75 %, adecuado para prototipos de tutores matemáticos.
- Benchmarking interno de pipelines de evaluación: el scorer `numeric_match_locale` con temperatura 0 y 2048 tokens máximos permite integrar el modelo en arneses de evaluación automática.
- Estudio de degradación multilingüe: los resultados en javanés, minangkabau y sundanés (entre el 21 % y el 27 %) permiten analizar curvas de degradación y calibrar expectativas antes de invertir en datos de esos idiomas.
- Docencia y formación: como ejemplo didáctico de ajuste fino con LoRA sobre un modelo de 3B, con hiperparámetros y datos completamente documentados en la model card.
- Prototipado de asistentes conversacionales en inglés de bajo coste computacional, aprovechando que el modelo cabe en GPU de consumo.

## Benchmarks y rendimiento

Evaluación publicada por el autor con el scorer `numeric_match_locale` (principal), temperatura de decodificación 0,0 y máximo de 2048 tokens. Intervalos de confianza de Wilson al 95 %. No hay referencia del modelo base disponible en la matriz de evaluación ("Base" y "Delta" figuran como desconocidos).

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | native, contrast base | 0,7498 [0,726; 0,772] | 1319 | ? | ? |
| id | English anchor, contrast base | 0,5997 [0,573; 0,626] | 1319 | ? | ? |
| jv | English anchor, contrast base | 0,2183 [0,197; 0,241] | 1319 | ? | ? |
| min | English anchor, contrast base | 0,2707 [0,247; 0,295] | 1319 | ? | ? |
| su | English anchor, contrast base | 0,2623 [0,239; 0,287] | 1319 | ? | ? |

Datos de evaluación: `sanggusti/gsm8k-en@675872dd`, `sanggusti/gsm8k-id@4123fdb5`, `sanggusti/gsm8k-jv@2b92d78b`, `sanggusti/gsm8k-min@d468efb6`, `sanggusti/gsm8k-su@f1708e79`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 3B en safetensors, la inferencia en fp16 requiere del orden de 6-7 GB de VRAM, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor. Un modelo de 3B es compatible con GPU de consumo tipo RTX 4090 o RTX 3090 en fp16, y con GPU profesionales (A100, H100) para despliegue con mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en fp16, y en configuraciones menores con cuantización (no se publican variantes cuantizadas).
- Opciones de despliegue: `transformers`, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repo). No se documentan adaptadores para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA SFT sobre Llama-3.2-3B-Instruct) | 3B | No disponible | 0,7498 | MIT | Hugging Face (167 descargas) |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3B | 128K (segun documentacion del base) | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face |
| Otros modelos de 3B ajustados a matematicas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos adicionales en la información proporcionada. La comparación directa con el modelo base no está publicada en la model card (los campos "Base" y "Delta" figuran como desconocidos).

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No está pensado como modelo de producción.
- Riesgo de alucinación: como todo modelo de 3B ajustado con SFT, puede generar razonamientos plausibles pero incorrectos en problemas matemáticos; la precisión del 74,98 % en inglés implica que aproximadamente uno de cada cuatro problemas falla.
- Rendimiento multilingüe bajo: en javanés, minangkabau y sundanés la precisión cae por debajo del 28 %, lo que desaconseja su uso en esos idiomas fuera de contextos de investigación.
- Sesgos: no se documentan análisis de sesgos en la información disponible; los sesgos del modelo base Llama 3.2 se heredan sin mitigación específica.
- Restricciones de licencia: el checkpoint declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License; conviene verificar la compatibilidad para uso comercial.
- Contexto: no se confirma la longitud de contexto efectiva tras el ajuste LoRA; el modelo base soporta 128K, pero la model card no lo verifica para este checkpoint.
- Datos de entrenamiento limitados: 914 filas y 3 épocas, lo que restringe la generalización fuera de la distribución de GSM8K en inglés.
- Sin variantes cuantizadas publicadas: el despliegue en hardware limitado requiere cuantizar manualmente.
- Repositorio de 6,5 GB: el tamaño es superior al esperado para un modelo de 3B en fp16 (aproximadamente 6 GB), lo que puede indicar la inclusión de pesos adicionales o del adaptador LoRA junto con el modelo fusionado; no se detalla en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Datasets de evaluación: `sanggusti/gsm8k-en`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-su` (repositorios en Hugging Face del mismo autor)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
