# SlayerLab/Slayer1B-1.10-Instruct-30.11

## Resumen

Slayer1B 1.10 Instruct 30.11 es un modelo de lenguaje de 1.073.912.851 parámetros (aproximadamente 1,07 mil millones) desarrollado por SlayerLab, especializado en conversación bilingüe polaco-inglés con capacidad de invocar herramientas (tool calling). Se trata de un ajuste fino supervisado (SFT) en dos etapas sobre el checkpoint del paso 21.450 del modelo base Slayer1B 1.10, y sucede al Slayer1B 1.09 Instruct 26.11. El modelo está diseñado para decidir si una consulta requiere una herramienta externa, invocarla y construir la respuesta a partir del resultado devuelto.

La arquitectura es un transformer decoder-only de 20 capas con dimensión oculta 2048, 16 cabezas de atención, activación SwiGLU, normalización RMSNorm, RoPE con theta 5e5, QK-norm, value residual y embeddings atados. El contexto es de 4.096 tokens y el tokenizador de 32.768 entradas se mantiene sin cambios respecto al modelo base. No es una arquitectura nativa de `transformers`: requiere el código de modelo incluido en el repositorio para cargarse.

El modelo se distribuye con licencia Apache 2.0 y se posiciona explícitamente como un checkpoint de investigación experimental, sin ajuste de seguridad. Su relevancia reside en el entrenamiento específico para tool calling en un tamaño muy reducido, con métricas declaradas de precisión equilibrada del 91,4% en la decisión de usar o no herramienta sobre filas retenidas, aunque el propio autor advierte que esas filas comparten fuentes con el entrenamiento. En tareas en vivo nunca vistas resuelve 14 de 30.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (20 capas, d=2048, 16 cabezas, SwiGLU, RMSNorm, RoPE θ=5e5, QK-norm, value residual, embeddings atados) |
| Parámetros totales | 1.073.912.851 (1,07B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | No disponible (pesos publicados en float32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32; `head.weight` atado a `tok.weight` y no almacenado) |
| Tokenizador | 32.768 tokens, sin cambios respecto al modelo base |
| Modelo base | SlayerLab/Slayer1B-1.10 (checkpoint `step-21450`) |
| Etapas de ajuste | Full fine-tune: 3.387 + 610 pasos de optimizador |
| Tamaño del repositorio | 4,3 GB |
| Formato de chat | ChatML con herramientas estilo Hermes |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 20 capas con dimensión 2048 y 16 cabezas de atención. Incorpora SwiGLU en las capas feed-forward, RMSNorm, RoPE con theta 5e5, QK-norm, value residual y embeddings atados entre la cabeza de salida y la matriz de tokens. El tokenizador conserva las 32.768 entradas del modelo base. Al no ser una arquitectura nativa de `transformers`, la carga exige el código de modelo incluido en el repositorio junto a los pesos.

El entrenamiento consistió en un ajuste fino completo de todos los pesos en dos etapas, con 3.387 y 610 pasos de optimizador respectivamente, partiendo del paso 21.450 de Slayer1B 1.10. Solo se empleó supervisión fina (SFT), sin RLHF ni DPO declarados. El formato de entrenamiento es ChatML con herramientas estilo Hermes: el modelo emite bloques `<tool_call>` con nombre y argumentos en JSON, y recibe los resultados en mensajes `tool` envueltos en `<tool_response>`. La segunda etapa contiene una llamada por turno del asistente, de modo que el host debe ejecutar una llamada cada vez. Los tokens especiales son `<|im_start|>` (1), `<|im_end|>` (2) y BOS `<|endoftext|>` (0).

## Capacidades

- Generación de texto conversacional en polaco e inglés.
- Decisión de uso de herramienta: determina si la consulta requiere una función externa o puede responderse directamente.
- Tool calling / function calling con formato Hermes: emite JSON estructurado con nombre de función y argumentos.
- Interpretación de resultados de herramientas devueltos por el host en `<tool_response>`.
- Escritura breve y redacción simple en ambos idiomas.
- Seguimiento de instrucciones básico (IFEval estricto 32,7%).
- Aritmética elemental limitada; el propio autor recomienda enrutar todo cálculo por una calculadora.
- No dispone de visión, audio, modo de razonamiento explícito (thinking) ni capacidades de agente autónomo multi-paso más allá de llamadas encadenadas sencillas.

## Casos de uso

- Chat de soporte breve en polaco o inglés: el modelo mantiene conversaciones multi-turno dentro de su ventana de 4.096 tokens, adecuado para consultas acotadas con validación en el host.
- Asistente con calculadora: para preguntas aritméticas como porcentajes o conversiones, el modelo emite una llamada a `calculator` y responde con el resultado; el host debe ejecutar y validar la expresión.
- Consulta de tipos de cambio y meteorología: el modelo invoca herramientas de datos en vivo (tasas, tiempo) y redacta la respuesta a partir del resultado devuelto.
- Gestión de notas y documentos cortos: llamadas a funciones de almacenamiento o recuperación de texto breve, con el host comprobando nombre y argumentos antes de ejecutar.
- Clasificación de intención tool/no-tool: usar el modelo como router ligero que decide si una consulta necesita una función externa antes de derivarla a otro sistema.
- Prototipado de pipelines de function calling: por su tamaño reducido y su formato Hermes explícito, sirve para validar el diseño de esquemas de herramientas y el bucle de ejecución en aplicaciones de investigación.
- Experimentación académica en modelos pequeños bilingües: útil como referencia para estudiar SFT en dos etapas y comportamiento de tool calling a escala de 1B.

## Benchmarks y rendimiento

Resultados medidos por el autor con decodificación greedy y el mismo código para todos los modelos. En negrita, este modelo.

| Prueba | n | 1.09 Instruct (E3) | E5 (interno, no publicado) | 1.10 Instruct 30.11 |
|---|---:|---:|---:|---:|
| Tareas en vivo nuevas (herramientas reales, web en vivo, nunca ajustado) resueltas | 30 | 9 | 7 | **14** |
| Tool o no tool, filas retenidas, precisión equilibrada | 489 | 51,1% | 70,1% | **91,4%** |
| — herramienta correcta cuando se necesita | 381 | 40,2% | 81,9% | **95,8%** |
| — sin llamada cuando no se necesita | 108 | 62,0% | 58,3% | **87,0%** |
| IFEval estricto (formato chat, ≤ 1.280 tokens nuevos) | 541 | 21,1 ± 1,8 | 22,7 ± 1,8 | **32,7 ± 2,0** |
| IFEval laxo | 541 | 22,0 | 24,0 | **35,3** |
| GSM8K inglés, zero-shot chat, sin calculadora | 1.319 | 4,2% | 4,0% | **11,9%** |
| Sonda de red team superada | 36 | 15 | 19 | **27** |

Desglose de tareas en vivo nuevas (resueltas / total):

| | datos en vivo (tasas, tiempo) | hechos web | recuperación de error | tool, no tool o preguntar | identidad | tareas de negocio | total |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1.09 Instruct (E3) | 2/6 | 3/4 | 0/2 | 3/7 | 0/3 | 1/8 | 9/30 |
| E5 | 2/6 | 2/4 | 0/2 | 3/7 | 0/3 | 0/8 | 7/30 |
| **1.10 Instruct** | **4/6** | **2/4** | **0/2** | **5/7** | **2/3** | **1/8** | **14/30** |

Advertencias del autor sobre estas cifras: las filas retenidas de tool calling provienen de las mismas fuentes que los datos de entrenamiento, por lo que el 91,4% refleja aprendizaje de patrones y no necesariamente decisión correcta en producción; la cifra más justa es 14 de 30 en tareas en vivo. Algunos tipos de fallo de red team se usaron para escribir filas de entrenamiento. En 30 tareas, una diferencia de 3 puede ser azar. Las tareas de negocio (comparación de ofertas, resúmenes de chat de grupo, informes de empresa) y la recuperación de enlaces caídos no se resuelven (1 de 8 y 0 de 2). En un conjunto anterior de 45 tareas en vivo resuelve 25 (E3: 15, E5: 13), pero la etapa 2 se desarrolló contra ese conjunto. Los benchmarks de conocimiento siguen el protocolo CodeSOTA (31 tareas), con log-likelihood 0-shot en float32 y sin plantilla de chat.

## Requisitos de hardware

- Pesos en float32: aproximadamente 4,3 GB de almacenamiento; para inferencia en float32 se requiere en torno a 4,5-5 GB de memoria, más el espacio para KV cache del contexto (4.096 tokens).
- En cuantización a 8 bits cabría en torno a 1,5-2 GB; a 4 bits, alrededor de 1 GB. No se publican cuantizaciones oficiales, por lo que habría que generarlas a partir de los safetensors.
- GPU consumer: cabe con holgura en cualquier GPU con 6 GB o más (RTX 3060, RTX 4060, RTX 4070, etc.), incluso en float32.
- GPU de datacenter: A100, H100 y similares no son necesarias por capacidad, aunque pueden usarse para servir muchas peticiones concurrentes.
- Despliegue: al no ser arquitectura nativa de `transformers`, no es directamente compatible con vLLM, TGI u Ollama sin adaptación. El autor proporciona `example.py` con torch, safetensors, tokenizers y huggingface_hub; el despliegue en producción requeriría portar el código de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Slayer1B 1.10 Instruct 30.11 | 1,07B | 4.096 | pl, en | Sí (formato Hermes) | Apache 2.0 | Hugging Face |
| Slayer1B 1.09 Instruct 26.11 | ~1,07B | 4.096 | pl, en | Sí | Apache 2.0 | Hugging Face |
| Slayer1B 1.10 (base) | ~1,07B | 4.096 | pl, en | No ajustado para ello | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada para establecer una comparación cuantitativa con otras familias de 1B parámetros.

## Limitaciones y advertencias

- Modelo de investigación de 1B parámetros: afirma hechos falsos con seguridad, comete errores aritméticos y puede malinterpretar resultados de herramientas.
- No está ajustado en seguridad (sin safety tuning); no debe usarse para decisiones médicas, legales, financieras o de seguridad.
- No desplegar ante usuarios finales sin salvaguardas propias.
- Toda llamada a herramienta debe validarse en la aplicación anfitriona antes de ejecutarse: comprobar nombre y argumentos, rechazar llamadas idénticas repetidas, detener tras unas cinco llamadas y pedir confirmación antes de acciones irreversibles. El modelo repite llamadas.
- Solo se ejecuta una llamada por turno del asistente; el host debe gestionar el bucle.
- Contexto limitado a 4.096 tokens; insuficiente para documentos largos o conversaciones extensas.
- Solo soporta polaco e inglés; no hay capacidades multilingües más allá de esos dos idiomas.
- Riesgo de alucinación elevado: GSM8K del 11,9% y tareas de negocio resueltas 1 de 8.
- No compatible de forma nativa con `transformers`, vLLM, TGI u Ollama; requiere el código de modelo del repositorio.
- Las métricas de tool calling sobre filas retenidas están infladas por solapamiento con el entrenamiento; usar las tareas en vivo (14/30) como referencia realista.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias del autor desaconsejan producción sin salvaguardas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Slayer1B-1.10-Instruct-30.11
- Modelo base: https://huggingface.co/SlayerLab/Slayer1B-1.10
- Modelo predecesor: https://huggingface.co/SlayerLab/Slayer1B-1.09-Instruct-26.11
- Checkpoints del modelo base: https://huggingface.co/SlayerLab/Slayer1B-1.10-checkpoints
- Resultados (imagen incluida en el repositorio): `assets/results.png`
