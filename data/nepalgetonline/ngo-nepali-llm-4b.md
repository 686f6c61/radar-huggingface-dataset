# nepalgetonline/ngo-nepali-llm-4b

## Resumen

ngo-nepali-llm-4b es un ajuste fino mediante LoRA del modelo google/gemma-4-E4B-it, desarrollado por Nepal Get Online para tareas acotadas de escritura empresarial en nepalí. No es un chatbot generalista: está especializado en cuatro tareas concretas que los negocios nepalíes realizan a diario, como convertir mensajes romanizados a devanagari con registro respetuoso, elevar el tono de nepalí informal o traducido automáticamente a un registro comercial cortés, traducir entre inglés y nepalí con un glosario fijado, y pulir microtextos de tienda, WhatsApp y web.

El modelo parte de la arquitectura Gemma 4 E4B (variante multimodal image-text-to-text) y conserva sus aproximadamente 8.000 millones de parámetros totales en formato safetensors. Se distribuye en múltiples formatos: pesos fusionados en bf16, adaptador LoRA, cuantizaciones GGUF y MLX. La licencia es Apache 2.0 y soporta nepalí y inglés.

Su relevancia radica en que aborda un nicho poco cubierto: la calidad del nepalí comercial con honoríficos (registro तपाईं), cumplimiento de glosario y pureza de escritura devanagari, superando a su modelo base en métricas específicas de esa tarea, según los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B, image-text-to-text) con ajuste LoRA |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (fusionado), LoRA r=16 α=32, GGUF Q4_K_M, GGUF Q8_0, MLX 4-bit, MLX 8-bit |
| Idiomas soportados | nepalí (ne), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado y LoRA), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-E4B-it, un transformer multimodal de la familia Gemma 4 en su variante E4B, que procesa entradas de imagen y texto y genera texto. Sobre esa base se aplicó un ajuste fino con LoRA (r=16, α=32), cuyo adaptador se distribuye por separado (155 MB) además de los pesos fusionados en bf16 (15 GB). El nombre interno durante el entrenamiento fue `ngo-nepali-llm v3`.

Los datos de entrenamiento provienen de los conjuntos CohereLabs/aya_dataset y Saugatkafley/Nepali-Roman-Transliteration, orientados a instrucciones multilingües y transliteración romanizada-nepalí. El autor no detalla el número de tokens ni la composición exacta del dataset. El entrenamiento se enfoca en cuatro instrucciones fijas (romanizado a nepalí cortés, informal a respetuoso, traducción EN-NE con glosario y pulido de microtextos), sin system prompt: la instrucción y el texto van en un único turno de usuario separados por una línea en blanco, con el modo de razonamiento desactivado (etiquetas think desactivadas). No se documenta el uso de RLHF o DPO.

## Capacidades

- Generación de texto en nepalí (devanagari) e inglés.
- Conversión de nepalí romanizado a devanagari con registro respetuoso (तपाईं).
- Elevación de tono: transformación de nepalí informal o traducido automáticamente a nepalí comercial respetuoso, eliminando palabras en hindi y usando grafías estándar.
- Traducción inglés-nepalí con glosario fijado (por ejemplo, फाराम en lugar de फर्म, भुक्तानी en lugar de पेमेन्ट) y conservación de nombres de marca en latín.
- Pulido de mensajes cortos de tienda, WhatsApp y web.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque el ajuste se centra en texto.
- No soporta tool calling ni razonamiento multi-paso como capacidad entrenada; es un especialista acotado.

## Casos de uso

- Atención al cliente por WhatsApp: el modelo convierte mensajes romanizados de clientes en respuestas en devanagari con registro respetuoso, adecuado para negocios que reciben entradas en transliteración informal.
- Traducción de contenido web corporativo: aplica el glosario de Nepal Get Online para mantener terminología coherente (फाराम, भुक्तानी, लिङ्क, डाटा) en la web y materiales de marketing en inglés y nepalí.
- Localización de microtextos de tienda: pule mensajes cortos de escaparate, redes o web para que suenen cálidos y correctos en devanagari, manteniendo el significado.
- Estandarización de comunicaciones internas: normaliza mensajes de empleados escritos en nepalí informal o traducidos por máquina a un registro comercial consistente.
- Generación de respuestas de soporte con honoríficos: garantiza el uso correcto del registro तपाईं en comunicaciones con clientes, con una precisión de honoríficos del 97,65 % según el benchmark del autor.
- Preparación de mensajes de pago y pedidos: convierte instrucciones romanizadas sobre pagos (por ejemplo, Fonepay) en texto nepalí correcto sin sustituir marcas locales por aplicaciones extranjeras.
- Despliegue en dispositivos Apple: mediante la versión MLX 4-bit (4 GB, 142,97 tok/s en M5 Max) puede integrarse en flujos locales de edición de textos comerciales.

## Benchmarks y rendimiento

El autor publica un benchmark interno de 250 filas de prompts de negocios nepalíes, con decodificación greedy (temperatura 0, máx. 200 tokens), plantilla de chat Gemma 4 con razonamiento desactivado y el mismo scorer determinista. No se entrenó con ese conjunto (0 solapamiento). Pesos bf16.

| Métrica | himalaya-gemma-4-e2b-it | Base gemma-4-E4B-it (bf16) | ngo-nepali-llm-4b |
|---|---:|---:|---:|
| Cumplimiento de glosario (%) | 55,05 | 64,22 | 79,82 |
| Precisión de honoríficos (%) | 91,55 | 93,43 | 97,65 |
| Limpieza / cero fugas (%) | 99,60 | 99,20 | 98,40 |
| Pureza de escritura (%) | 97,45 | 97,02 | 97,87 |
| chrF++ | 54,25 | 62,24 | 63,95 |
| BLEU | 25,21 | 38,55 | 42,24 |
| Exact match (%) | 6,40 | 8,80 | 12,00 |

Por tarea (extracto):

| Tarea (filas) | Métrica | Himalaya AI | Base (bf16) | ngo-nepali-llm-4b |
|---|---|---:|---:|---:|
| Romanizado a honorífico (63) | Glosario / Honorífico (%) | 33,33 / 90,48 | 66,67 / 95,24 | 80,00 / 95,24 |
| | chrF++ / BLEU | 57,07 / 29,67 | 70,12 / 47,31 | 66,37 / 41,80 |
| Informal a honorífico (62) | Glosario / Honorífico (%) | 43,48 / 92,00 | 56,52 / 98,00 | 73,91 / 100,00 |
| | chrF++ / BLEU | 64,83 / 38,38 | 66,47 / 39,49 | 77,84 / 59,22 |
| Traducción con glosario (63) | Glosario / Honorífico (%) | 68,42 / 97,62 | 66,67 / 100,00 | 78,95 / 95,24 |
| | chrF++ / BLEU | 69,43 / 43,21 | 71,53 / 47,01 | 72,36 / 51,92 |
| Microtexto de tienda (62) | Glosario / Honorífico (%) | 42,86 / 87,93 | 64,29 / 82,76 | 92,86 / 100,00 |
| | chrF++ / BLEU | 31,76 / 6,18 | 38,52 / 14,61 | 43,44 / 20,35 |

El autor reconoce que en entrada romanizada el modelo base supera al ajuste en chrF++ y BLEU, y que la puerta de calidad contra el base bf16 pasa 4 de 5 criterios: la ganancia en chrF++ (+1,71) queda por debajo del objetivo propio de +3,0.

## Requisitos de hardware

- Pesos fusionados bf16: 15 GB en disco; inferencia en GPU requiere al menos ~16-18 GB de VRAM en bf16.
- GGUF Q4_K_M: 5,0 GB; probado con llama.cpp b8680 en Metal a 104,5 tok/s.
- GGUF Q8_0: 7,5 GB.
- MLX 4-bit: 4,0 GB; 142,97 tok/s con pico de 4,35 GB de RAM en Apple M5 Max.
- MLX 8-bit: 7,5 GB; 87,64 tok/s con pico de 8,09 GB de RAM en Apple M5 Max.
- Cabe en GPUs de consumo con suficiente VRAM para cuantizaciones 4-bit u 8-bit (por ejemplo, RTX 4090 de 24 GB para bf16 y cuantizaciones superiores); no se especifican modelos concretos de GPU más allá de Apple M5 Max.
- Opciones de despliegue: Transformers, llama.cpp, mlx-lm. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Throughput conocido: 104,5 tok/s (llama.cpp Q4_K_M, Metal) y 142,97 tok/s (MLX 4-bit, M5 Max).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ngo-nepali-llm-4b | ~8B (base E4B) | no disponible | Apache 2.0 | Especialista en nepalí comercial; mejor glosario y honoríficos del benchmark |
| himalaya-ai/himalaya-gemma-4-e2b-it | base E2B (menor) | no disponible | no disponible | Especialista comparable; peor en glosario y honoríficos según el benchmark del autor |
| google/gemma-4-E4B-it | ~8B | no disponible | no disponible | Modelo base generalista; mejor chrF++/BLEU en entrada romanizada, peor glosario |

## Limitaciones y advertencias

- Es un especialista acotado: no debe usarse para respuestas legales, fiscales, de precios o factuales.
- Riesgo de alucinación fuera de las cuatro tareas entrenadas; el autor lo advierte explícitamente.
- En entrada romanizada, el modelo base obtiene mejores chrF++ y BLEU que este ajuste.
- La ganancia en chrF++ frente al base no alcanza el objetivo de calidad interno (+1,71 frente a +3,0).
- La limpieza / cero fugas baja ligeramente respecto al base (98,40 % frente a 99,20 %).
- Solo soporta nepalí e inglés; no hay cobertura multilingüe más amplia.
- No se documenta tool calling ni razonamiento multi-paso; el modo de razonamiento debe desactivarse (etiquetas think desactivadas).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4.
- El benchmark es interno del autor (250 filas) y no ha sido validado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-llm-4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Saugatkafley/Nepali-Roman-Transliteration: https://huggingface.co/datasets/Saugatkafley/Nepali-Roman-Transliteration
- Modelo comparado himalaya-ai/himalaya-gemma-4-e2b-it: https://huggingface.co/himalaya-ai/himalaya-gemma-4-e2b-it
