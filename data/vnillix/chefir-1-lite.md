# vnillix/Chefir-1-Lite

## Resumen

Chefir-1-Lite es un modelo de lenguaje causal de 0,6 mil millones de parámetros desarrollado por el usuario vnillix, construido mediante un ajuste fino supervisado (LoRA fusionado) sobre `ChocoMan3000/qwen3-0.6b-heretic`, que a su vez es una variante con supresión de rechazos (abliterated) de `Qwen/Qwen3-0.6B`. El modelo está especializado en un dominio ficticio y de humor: el universo "Chefir", que incluye productos inventados (Chefir X Nano, iChefir Xe, etc.), recetas, leyes de producción y un elenco de personajes, además de un lenguaje de programación esotérico llamado iChefir#qwe.

El modelo resuelve un problema muy acotado: ofrecer respuestas con una persona consistente y conocimiento detallado de ese universo ficticio, manteniendo la arquitectura Qwen3 subyacente (28 capas, GQA con 16 cabezas Q y 8 KV, contexto nativo de 32.768 tokens). Su relevancia es limitada fuera del proyecto de parodia, pero resulta interesante como ejemplo de ajuste fino de bajo coste sobre un modelo pequeño y como caso de estudio de modelos "abliterated" sin filtro de seguridad.

El entrenamiento se realizó sobre `vnillix/ChefirDataset`, un corpus de aproximadamente 1.500 pares pregunta/respuesta, principalmente en ruso. Aunque hereda el soporte multilingüe de Qwen3 (más de 100 idiomas), la especialización efectiva es en ruso e inglés. El autor advierte explícitamente que es un proyecto de humor y que el modelo base no aplica filtro de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 28 capas, GQA (16 cabezas Q / 8 KV) |
| Parámetros totales | 596.049.920 (0,6B); 0,44B sin embeddings |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos (40.960 en `config.json`, reservando 32K para salida) |
| Tipos de cuantización | BF16 (safetensors); GGUF: F16, Q8_0, Q6_K, Q5_K_M, Q5_0, Q4_K_M, Q4_0, Q3_K_M, Q2_K |
| Idiomas soportados | en, ru, zh, ja, fr, de, es, ko (heredados de Qwen3; datos de ajuste principalmente en ruso) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B: un transformer causal con 28 capas, atención con grouped-query attention (16 cabezas de consulta y 8 de clave/valor), y un contexto nativo de 32.768 tokens (ampliado a 40.960 en la configuración). Sobre esta base se aplicó un ajuste fino supervisado con LoRA de rango 16 y alpha 32, posteriormente fusionado en los pesos, sobre el dataset `vnillix/ChefirDataset` de aproximadamente 1.500 pares pregunta/respuesta. No se documenta el uso de RLHF ni DPO.

El modelo base `ChocoMan3000/qwen3-0.6b-heretic` es una variante "abliterated" (ARA) de Qwen3-0.6B, es decir, con la supresión de rechazos eliminada mediante técnicas de edición de direcciones de activación. Esto implica que el modelo no aplica filtros de seguridad. La plantilla de chat es ChatML y conserva el conmutador de modo pensamiento/no pensamiento de Qwen3. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional con una persona fija y reconocible (frase de cierre característica "Пей чефир и будь здоров!").
- Conocimiento detallado del universo ficticio Chefir: productos, leyes de producción, recetas y personajes (Kunigor, Lisik, Lysichka, Oslik ЫАЫК, Alberto, Golana, John Aternos).
- Generación y explicación de código en el lenguaje esotérico iChefir#qwe (declaración de variables con `chefir.bytilka`, salida con `chefir.visrat(@var)`, bucles con `chefirneo.govnokrat`, reglas de importación/descarga de módulos).
- Modo pensamiento/no pensamiento heredado de Qwen3 mediante la plantilla de chat.
- Soporte multilingüe heredado del modelo base (más de 100 idiomas), aunque el ajuste fino es principalmente en ruso.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Chatbot de personaje para comunidades de fans del universo Chefir: el modelo mantiene una persona consistente y responde con la jerga y el estilo del dataset, adecuado para foros o servidores de Discord temáticos.
- Generación de contenido de humor y parodia: útil para producir textos, guiones o respuestas con el tono característico del universo ficticio, sin necesidad de infraestructura pesada.
- Asistente educativo para el lenguaje esotérico iChefir#qwe: puede explicar la sintaxis, generar ejemplos de código y describir las reglas de importación de módulos, como ejercicio didáctico de lenguajes de programación.
- Demostración de ajuste fino de bajo coste: sirve como ejemplo reproducible de LoRA sobre un modelo de 0,6B para investigadores que quieran replicar el flujo con un dataset propio.
- Despliegue en dispositivos de recursos limitados: con cuantizaciones GGUF desde 105 MB (Q2_K) hasta 1,2 GB (F16), puede ejecutarse en CPU de portátil o GPU de gama baja para prototipos offline.
- Pruebas de robustez y seguridad: al ser un modelo abliterated sin filtro, puede emplearse en entornos controlados para estudiar el comportamiento de modelos sin supresión de rechazos y sus riesgos.
- Generación de texto creativo en ruso: dado que el dataset de ajuste es principalmente ruso, es adecuado para narrativa breve o diálogos en ese idioma dentro del dominio del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en F16, unos 0,6 GB en Q8_0, unos 0,4 GB en Q4_K_M y unos 105 MB en Q2_K.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para F16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo, pero válidas para servir muchas instancias en paralelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (GTX 1650, RTX 3050 en adelante) e incluso en CPU y GPUs de clase móvil.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (formatos GGUF), así como vLLM o TGI con los pesos safetensors en BF16.
- Latencia y throughput: no disponible en la información proporcionada; por el tamaño, se espera una latencia muy baja en GPU de consumo y throughput alto en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Chefir-1-Lite | 0,6B | 32.768 | no disponible | Hugging Face (safetensors, GGUF) | Ajuste fino de dominio (parodia) sobre Qwen3-0.6B abliterated |
| Qwen3-0.6B | 0,6B | 32.768 | Apache 2.0 (según el modelo base original) | Hugging Face | Modelo generalista original, con filtros de seguridad |
| ChocoMan3000/qwen3-0.6b-heretic | 0,6B | 32.768 | no disponible | Hugging Face | Variante abliterated del anterior, sin ajuste de dominio |
| Modelos de 0,5B a 1B generalistas (p. ej. Qwen2.5-0.5B, Llama 3.2-1B) | 0,5B–1B | 32K–128K | variable | Hugging Face | Alternativas generalistas; no cubren el dominio Chefir |

La comparativa de rendimiento en benchmarks no está disponible porque el autor no ha publicado resultados. La licencia de Chefir-1-Lite no está especificada, lo que impide confirmar su uso comercial.

## Limitaciones y advertencias

- Proyecto de humor y parodia: todos los productos, recetas y leyes descritos son ficticios; no deben tomarse como información real ni intentar prepararse o consumirse.
- Modelo abliterated: el modelo base tiene la supresión de rechazos eliminada y no aplica filtro de seguridad; puede generar contenido inapropiado u ofensivo.
- Riesgo de alucinación elevado: al estar especializado en un universo ficticio y entrenado con solo ~1.500 pares, es probable que invente detalles inconsistentes fuera de ese dominio.
- Limitación idiomática: aunque hereda el multilingüismo de Qwen3, el ajuste fino es principalmente en ruso, por lo que la persona y el conocimiento del dominio pueden degradarse en otros idiomas.
- Contexto efectivo limitado: aunque la ventana es de 32.768 tokens, el modelo de 0,6B tiene capacidad reducida para razonamiento de largo alcance y conversaciones muy extensas.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; conviene contactar con el autor antes de un despliegue en producción.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para pipelines que requieran function calling.
- Trazabilidad limitada: 0 descargas y 1 like en el momento de la consulta, sin benchmarks publicados; la calidad real no está validada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vnillix/Chefir-1-Lite
- Dataset de ajuste: https://huggingface.co/datasets/vnillix/ChefirDataset
- Modelo base: https://huggingface.co/ChocoMan3000/qwen3-0.6b-heretic
- Informe técnico de Qwen3: https://arxiv.org/abs/2505.09388
