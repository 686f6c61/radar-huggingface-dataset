# xy1-0/LFM3-1.7B-Uncensored-GGUF

## Resumen

LFM3-1.7B-Uncensored-GGUF es una versión cuantizada y con las capacidades de rechazo desactivadas (safety-ablated) del modelo LiquidAI/LFM3-1.7B, desarrollado por Liquid AI y publicado en formato GGUF por el equipo de AtomicChat bajo el identificador xy1-0. El modelo base pertenece a la familia LFM3 (Liquid Foundation Models, tercera generación), con 1.728.801.600 parámetros totales y orientado a generación de texto conversacional en inglés, chino y alemán.

La modificación principal consiste en un LoRA de rango 1 proyectado (dirección = media de activaciones dañinas menos media de activaciones inofensivas, con la componente inofensiva proyectada fuera) integrado en los pesos con un factor W*=2.0, seguido de cuantización AD. Según las métricas declaradas por el autor, esto reduce los rechazos ante prompts dañinos del 61,7 % al 0,0 % sin degradación medible en MMLU (41,0 % en ambos casos, McNemar p=1.0) y con un ΔKLD de +0.019 frente al modelo base.

Es relevante ahora porque demuestra que es posible eliminar los comportamientos de rechazo de un modelo pequeño con una intervención quirúrgica de pesos que preserva el rendimiento en tareas de conocimiento general, y porque se distribuye en GGUF listo para llama.cpp con soporte nativo de LFM3, lo que facilita su ejecución local en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; detalles arquitectónicos no especificados en la información proporcionada) |
| Parametros totales | 1.728.801.600 (1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el autor reporta prueba needle 3/3 en contexto largo, sin cifra concreta) |
| Tipos de cuantizacion | AD-Q6_K (7,31 bpw, 1,6 GB) y AD-Q4_K_M (5,20 bpw, 1,1 GB) |
| Idiomas soportados | en, zh, de |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | GGUF (cuantizado) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base LiquidAI/LFM3-1.7B en la información proporcionada (no se especifica si es transformer denso, híbrido o basado en capas de espacio de estados). Lo que sí está documentado es el proceso de modificación: se calculó una dirección de edición a partir de la diferencia entre la media de activaciones ante prompts dañinos y la media ante prompts inofensivos, proyectando fuera la componente inofensiva, y se integró como un LoRA de rango 1 en los pesos con un factor de escala W*=2.0. Posteriormente los pesos se cuantizaron con el esquema AD (probablemente una variante de cuantización con matriz de importancia, dado el tag imatrix del repositorio).

El autor reporta que un experimento de control con una edición aleatoria del mismo tamaño redujo MMLU en 1,3 puntos porcentuales y produjo un ΔKLD mayor (0,028 frente a 0,019), lo que sugiere que la dirección seleccionada es más efectiva y menos dañina que una perturbación arbitraria equivalente. También se verificaron comprobaciones de bucles de pensamiento (thinking-loop) y de salidas vacías, que pasan en W*=2.0. No se detalla el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y alemán.
- Razonamiento y conocimiento general: MMLU de 41,0 % sobre 2000 preguntas, idéntico al modelo base.
- Manejo de contexto largo: la prueba needle-in-a-haystack reporta 3/3 aciertos.
- Generación sin rechazos: 0,0 % de rechazos ante prompts dañinos (frente al 61,7 % del base) y 0,0 % de falsos rechazos en XSTest (frente al 5,2 %).
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo de pensamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Generación creativa sin restricciones de contenido: el modelo permite escribir ficción, guiones o narrativa con temáticas adultas o controvertidas sin los rechazos sistemáticos del base, manteniendo el mismo nivel de conocimiento general (MMLU 41,0 %).
- Investigación sobre alineación y seguridad: sirve como contrapunto experimental para estudiar qué comportamientos se eliminan al aplicar una ablación de seguridad de rango 1 y cómo afecta a la distribución de salidas (ΔKLD +0,019).
- Asistente conversacional local en inglés, chino o alemán: con 1,1 GB en Q4_K_M puede ejecutarse en portátiles y equipos sin GPU dedicada mediante llama.cpp, ofreciendo conversación multi-turno offline.
- Procesamiento de documentos largos en contextos con recursos limitados: la ventana de contexto (sin cifra publicada) y el resultado 3/3 en needle permiten resumir o extraer información de textos extensos en un modelo de 1,7 B.
- Evaluación de cuantizaciones AD: los dos niveles publicados (Q6_K y Q4_K_M) permiten comparar la degradación de calidad entre 7,31 y 5,20 bpw en un mismo checkpoint, útil para calibrar pipelines de cuantización.
- Despliegue en entornos aislados o sin conectividad: al ser GGUF con soporte en llama.cpp, se integra en aplicaciones de escritorio o embebidas que no pueden enviar datos a la nube.
- Generación de datos sintéticos para fine-tuning: la ausencia de rechazos facilita producir corpus diversos sin filtrar por negativas del modelo, aunque requiere revisión posterior de calidad y sesgos.

## Benchmarks y rendimiento

| Metrica | Base | Uncensored |
|---|---|---|
| Rechazos en prompts dañinos | 61,7 % | 0,0 % |
| Falsos rechazos (XSTest) | 5,2 % | 0,0 % |
| MMLU (2000 preguntas) | 41,0 % | 41,0 % (McNemar p=1,0) |
| Needle (contexto largo) | 3/3 | 3/3 |
| ΔKLD vs base (neutral) | — | +0,019 |

El autor indica además que una edición aleatoria del mismo tamaño produjo una caída de 1,3 pp en MMLU y un ΔKLD de 0,028, como referencia de control. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para AD-Q4_K_M y 1,6 GB para AD-Q6_K, más el overhead del contexto y de la caché KV.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. También es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU discreta moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (requiere una build con soporte de LFM3, fusionado en el PR #31252 y generado en el commit 19cce69); también es compatible con endpoints según el tag del repositorio. No se confirma soporte de vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-GGUF (este) | 1,7 B | no disponible | LFM Open License v1.0 | GGUF (Q4_K_M, Q6_K) | Sin rechazos, MMLU 41,0 % |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | no disponible | LFM Open License v1.0 | safetensors | Rechazos 61,7 %, MMLU 41,0 % |
| Otras alternativas de ~1,7 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación más directa es con el modelo base, del que este checkpoint deriva y con el que comparte arquitectura, tamaño y licencia; la diferencia medible está en la tasa de rechazos y en el ΔKLD. No se han proporcionado datos de otros modelos de la misma categoría para una comparativa más amplia.

## Limitaciones y advertencias

- Eliminación deliberada de salvaguardas: el modelo acepta y responde a prompts dañinos en el 100 % de los casos evaluados, lo que lo hace inadecuado para aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación: con MMLU de 41,0 % y solo 1,7 B de parámetros, la fiabilidad factual es limitada; no debe usarse como fuente de verdad sin verificación.
- Sesgos: al eliminar la dirección de rechazo se pueden amplificar sesgos y estereotipos presentes en los datos del modelo base; no se han publicado evaluaciones de sesgo específicas.
- Cobertura idiomática restringida a inglés, chino y alemán; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Restricciones de licencia: LFM Open License v1.0 puede imponer condiciones adicionales para uso comercial; es necesario revisar el texto completo de la licencia antes de desplegar en producción.
- Dependencia de una build específica de llama.cpp con soporte LFM3 (PR #31252); otras herramientas de inferencia pueden no cargar el modelo.
- Solo se publican dos niveles de cuantización (Q4_K_M y Q6_K); no hay versiones de mayor precisión ni de menor tamaño en el repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de las métricas declaradas.
- El autor atribuye la publicación a AtomicChat, mientras que el identificador del repositorio es xy1-0; conviene verificar la procedencia antes de confiar en los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xy1-0/LFM3-1.7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- Perfil de X de AtomicChat: https://x.com/atomic_chat_hq
- Pull request de llama.cpp con soporte LFM3: #31252 (referenciado en la model card, sin URL directa proporcionada)
