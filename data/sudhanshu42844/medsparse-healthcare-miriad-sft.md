# sudhanshu42844/medsparse-healthcare-miriad-sft

## Resumen

MedSparse Healthcare — MIRIAD Full-Parameter SFT es un modelo de lenguaje de 38.779.008 parámetros con arquitectura de mezcla de expertos dispersa (sparse MoE), desarrollado por sudhanshu42844. Se entrena desde cero sobre texto del dominio sanitario y después se ajusta con supervisión (SFT) de parámetros completos sobre el conjunto de datos médicos MIRIAD 5.8M, todo ello en una única GPU de consumo. No es un checkpoint oficial de Mistral ni de Mixtral, ni es compatible con `AutoModelForCausalLM` de Transformers: usa una arquitectura propia inspirada en Mixtral y requiere código de carga específico.

El modelo resuelve, en el ámbito de la investigación, la generación de respuestas educativas de tipo pregunta-respuesta médica en inglés. Su relevancia radica en que demuestra que un MoE disperso de menos de 40M de parámetros puede entrenarse y ajustarse por completo en hardware asequible, lo que lo convierte en una referencia para estudiar enrutamiento de expertos, eficiencia de entrenamiento y límites de la capacidad factual en modelos muy pequeños. La ventana configurada es de 2.048 posiciones, aunque el entrenamiento se realizó con secuencias de 192 tokens y las entradas más largas no se han probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos dispersa (sparse MoE, inspirada en Mixtral) con atención de consultas agrupadas (GQA) |
| Parametros totales | 38.779.008 |
| Parametros activos | No disponible (4 expertos por bloque, enrutamiento top-2) |
| Longitud de contexto | 2.048 posiciones configuradas; entrenado con 192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF o similares) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch / safetensors (tamaño del repositorio: 0,2 GB) |

Otros datos de configuración: 4 capas, tamaño oculto 384, 6 cabezas de consulta y 2 de clave-valor, tamaño intermedio de experto 768 y vocabulario de 30.001 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer con 4 bloques de mezcla de expertos, cada uno con 4 expertos y enrutamiento top-2, tamaño oculto de 384 y tamaño intermedio de experto de 768. Emplea atención de consultas agrupadas con 6 cabezas de consulta y 2 de clave-valor, y un vocabulario de 30.001 tokens. No es un checkpoint estándar de Transformers: el autor proporciona scripts propios de carga (`load_model.py`) y la conversión a otros formatos no está documentada.

El linaje de entrenamiento consta de tres etapas: preentrenamiento desde inicialización aleatoria sobre texto del dominio sanitario; SFT médico sobre FreedomIntelligence/medical-o1-reasoning-SFT (modelo base `sudhanshu42844/medsparse-healthcare-medical-sft`); y, finalmente, SFT de parámetros completos sobre MIRIAD (5.821.948 pares pregunta-respuesta), actualizando todos los pesos con un optimizador AdamW nuevo. El ajuste usó pérdida de entropía cruzada solo sobre la respuesta (prompt enmascarado) más una pérdida de equilibrio de carga de expertos, longitud de secuencia 192, tamaño de lote 1 con acumulación de gradiente 4, lr 2e-05, weight decay 0.01, 100 pasos de calentamiento y precisión FP32. El checkpoint corresponde al paso 1.507.000 del optimizador, con 6.031.000 ejemplos procesados (incluidas repeticiones) y una mejor entropía cruzada de validación de 2,1897 sobre 64 ejemplos retenidos. El 6,6 % de las respuestas de entrenamiento (398.337) se truncaron para caber en 192 tokens. La cobertura completa de MIRIAD no está verificada: el lector en streaming con `skip()` no se alineó con el flujo aleatorio y el contador de la época 0 llegó a 6.150.107 filas, 328.159 por encima del total del conjunto, de modo que algunos pares se vieron más de una vez y otros pueden no haberse visto nunca.

## Capacidades

- Generación de texto en inglés con formato de prompt fijo (`### System:`, `### User:`, `### Assistant:`).
- Respuestas educativas de tipo pregunta-respuesta médica, orientadas a la consulta de conceptos clínicos generales.
- Enrutamiento disperso de expertos (top-2 sobre 4 expertos por bloque), útil para estudiar comportamiento de MoE en modelos pequeños.
- Ajuste de parámetros completos sobre datos de dominio, lo que permite reproducir el pipeline con scripts propios.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multietapa, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés.
- Inferencia con decodificación voraz y penalización de repetición 1.2 en las evaluaciones del autor.

## Casos de uso

- Investigación académica sobre MoE dispersos: sirve como banco de pruebas reproducible de 38,8M de parámetros para medir equilibrio de carga de expertos, pérdida de enrutamiento y efecto del ajuste completo frente a LoRA, con scripts y datos públicos.
- Educación y formación sanitaria simulada: puede generar explicaciones introductorias de conceptos médicos en inglés para materiales de estudio, siempre que un profesional revise cada salida por su baja precisión factual.
- Generación de datos sintéticos de dominio médico para experimentos de destilación o aumento de datos: su formato de prompt fijo facilita la producción masiva de pares pregunta-respuesta de bajo coste, sujetos a filtrado posterior.
- Evaluación de pipelines de entrenamiento en hardware de consumo: permite validar recetas de preentrenamiento y SFT de parámetros completos en una sola GPU antes de escalar a modelos mayores.
- Prototipado de asistentes de consulta documental en inglés: integrado detrás de un recuperador (RAG) que aporte el contexto clínico, el modelo puede redactar borradores de respuesta que después se validan contra la fuente.
- Estudio de seguridad y alucinación en modelos pequeños: su tendencia documentada a inventar tratamientos y a confundir términos lo convierte en un caso útil para diseñar detectores de errores factuales y pruebas de robustez.
- Docencia en ingeniería de IA: ejemplo práctico de arquitectura MoE personalizada, formato de pesos safetensors y despliegue con PyTorch sin dependencia de `AutoModelForCausalLM`.

## Benchmarks y rendimiento

Evaluación sobre 15 preguntas procedentes de 15 artículos retenidos distintos (una por pregunta), con decodificación voraz y penalización de repetición 1.2. La perplejidad se mide sobre las respuestas de referencia de MIRIAD y el F1 de solapamiento de palabras es una métrica léxica aproximada, no una medida de corrección médica.

| Modelo | Perplejidad en respuestas de referencia (menor es mejor) | F1 medio de solapamiento de palabras (mayor es mejor) |
|---|---|---|
| MedSparse (MIRIAD SFT) | 9,50 | 0,346 |
| Antes de MIRIAD (etapa 2) | 383,49 | 0,185 |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni de ningún benchmark clínico estándar. La lectura informal de las 15 respuestas por parte del autor indica que unas 3 de 15 eran correctas o mayoritariamente correctas, 5 estaban dentro del tema pero eran vagas o incompletas y 7 eran erróneas; entre los errores se citan confundir la frecuencia de palada con la enfermedad cerebrovascular, inventar tratamientos cardíacos para el metilnicotinato, describir el isoxsuprina como antioxidante anticancerígeno y situar Irán en el Magreb.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, unos 155 MB solo de pesos (38,8M × 4 bytes), más el estado de la caché KV; cabe holgadamente en cualquier GPU con 1-2 GB de VRAM. En FP16 serían unos 78 MB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU; el autor entrenó y ajustó en una única GPU de consumo.
- Cabe en GPU de consumo: sí, en todas las actuales; el cuello de botella no es la memoria sino la compatibilidad del código de carga.
- Opciones de despliegue: PyTorch con los scripts del repositorio (`load_model.py --sft`), safetensors y `huggingface_hub`. No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni formatos GGUF, al no ser un checkpoint estándar de Transformers.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se inspira en Mixtral (MoE disperso con enrutamiento top-2), pero con 4 capas, 384 de dimensión oculta y 4 expertos frente a las arquitecturas de miles de millones de parámetros de la familia Mistral; la comparación cuantitativa de parámetros, contexto, rendimiento y licencia con alternativas concretas no está disponible en la documentación del autor.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedSparse Healthcare MIRIAD SFT | 38.779.008 | 2.048 configurados (192 entrenados) | Apache 2.0 | Hugging Face, código propio |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo pequeño (38,8M de parámetros): se esperan errores factuales, omisiones y alucinaciones con alta confianza; el propio autor califica la precisión factual como baja.
- Solo uso de investigación: no debe emplearse para diagnóstico, tratamiento, triaje, dosificación de medicamentos ni ninguna decisión sobre una persona real.
- Entrenado con ventanas de 192 tokens: las respuestas largas del entrenamiento se truncaron, por lo que las salidas tienden a ser cortas y las entradas más largas que 192 tokens no se han probado.
- Los datos MIRIAD contienen respuestas generadas por modelos de lenguaje a partir de artículos científicos y pueden incluir errores propios.
- No se ha realizado ninguna evaluación de seguridad clínica, equidad, robustez, privacidad ni seguridad de medicamentos.
- Cobertura del conjunto de datos no verificada: algunas preguntas se entrenaron varias veces y otras pueden no haberse visto nunca.
- El modelo no es un checkpoint `AutoModelForCausalLM` ni pesos oficiales de Mistral/Mixtral; requiere el código de carga del repositorio y no es portable a herramientas estándar de inferencia.
- Idiomas: únicamente inglés; no hay evidencia de calidad en castellano.
- Licencia Apache 2.0: permitiría uso comercial desde el punto de vista legal, pero la advertencia del autor ("research only") y la ausencia de validación clínica desaconsejan cualquier uso en producción sanitaria.
- Las métricas publicadas (perplejidad y F1 léxico sobre 15 ejemplos) son comprobaciones de desarrollo, no un benchmark clínico.

## Enlaces

- Hugging Face: https://huggingface.co/sudhanshu42844/medsparse-healthcare-miriad-sft
- Modelo base (etapa 2): https://huggingface.co/sudhanshu42844/medsparse-healthcare-medical-sft
- Conjunto de datos MIRIAD: https://huggingface.co/datasets/miriad/miriad-5.8M
- Página del proyecto: https://su394611-del.github.io/MedSparse-Healthcare-LLM-From-Scratch/
- Código fuente: https://github.com/su394611-del/MedSparse-Healthcare-LLM-From-Scratch
- Informe técnico (Zenodo): https://zenodo.org/records/24529096
- Artículo arXiv referenciado en los metadatos: arxiv:2506.06091 (https://arxiv.org/abs/2506.06091)
- Conjunto de datos de SFT médico de la etapa 2, según la model card: FreedomIntelligence/medical-o1-reasoning-SFT (referencia textual sin URL directa en la información disponible)
