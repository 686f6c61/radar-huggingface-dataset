# TreyPrograms/V-Murder-Drone-MiniCPM5-1B-GGUF

## Resumen

V-Murder-Drone-MiniCPM5-1B-GGUF es un modelo de lenguaje conversacional publicado por el usuario TreyPrograms en Hugging Face. Se trata de un fine-tune no oficial (fan model) del modelo base openbmb/MiniCPM5-1B, entrenado mediante LoRA (r=16) para imitar el estilo de conversación del personaje Serial Designation V de la serie animada *Murder Drones*, con un registro sarcástico, protector y con toques de humor negro. El modelo se distribuye exclusivamente en formato GGUF, con una amplia batería de cuantizaciones (desde F32 hasta Q1_0) pensadas para ejecutarse en llama.cpp, lo que permite desplegarlo en hardware muy modesto, incluidos teléfonos.

El interés de esta ficha radica en su valor como ejemplo de especialización de un modelo pequeño (1B parámetros) para roleplay de personaje mediante LoRA y cuantización GGUF, no en sus capacidades generales de razonamiento o código, que hereda del modelo base y no se han evaluado de forma independiente. El autor indica que el entrenamiento se realizó con 194 filas de datos (116 pares escritos a mano en personaje más datos generados de matemáticas y capitales), 8 épocas, con un entrenador propio en PyTorch puro sobre una A100 de Colab. La licencia declarada es Apache 2.0 para el modelo base, pero el personaje pertenece a Glitch Productions y el autor restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-1B); el fine-tune es un adaptador LoRA r=16 fusionado y cuantizado a GGUF |
| Parametros totales | 1B (según el nombre del modelo base; el recuento no está verificado en el repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecución usa `-c 2048` |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | no disponibles (la model card no los declara) |
| Licencia | Apache 2.0 (modelo base); uso no comercial declarado por el autor por los derechos del personaje |
| Formato de pesos | GGUF (único formato publicado) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-1B, un transformer de aproximadamente 1B parámetros. Sobre él se aplicó un adaptador LoRA de rango 16 entrenado durante 8 épocas con un conjunto de datos de 194 filas: 116 pares conversacionales escritos a mano en el personaje de V y el resto generados automáticamente sobre matemáticas y capitales. El entrenamiento se llevó a cabo con un entrenador casero en PyTorch puro (sin transformers ni peft) sobre una GPU A100 de Google Colab. Posteriormente, el adaptador se fusionó con los pesos base y se cuantizó a GGUF en múltiples formatos.

El formato de chat es ChatML con modo "no-think": el bloque think se rellena vacío, de modo que el modelo responde directamente sin deliberación intermedia. El autor recomienda Q4_K_M para dispositivos móviles y Q8_0 si hay espacio suficiente. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de la propia especialización por LoRA.

## Capacidades

- Generación de texto conversacional en el estilo del personaje V (sarcástico, protector, con humor negro).
- Roleplay multi-turno con formato ChatML.
- Respuestas directas sin modo de razonamiento (bloque think vacío pre-rellenado).
- Capacidades heredadas del modelo base MiniCPM5-1B (no documentadas ni evaluadas en esta model card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no declaradas).
- Capacidades especiales (visión, audio, thinking mode): no disponibles; el modo think está explícitamente desactivado.

## Casos de uso

- Roleplay de personaje en aplicaciones de chat: el modelo está entrenado específicamente para mantener la voz de V en conversaciones multi-turno con formato ChatML, por lo que es adecuado para bots de personaje en Discord, Telegram o interfaces web locales.
- Ejecución en dispositivos móviles o hardware de gama baja: la cuantización Q4_K_M está recomendada por el autor para teléfonos, permitiendo inferencia local con llama.cpp en equipos sin GPU dedicada.
- Prototipado de pipelines de fine-tuning con LoRA: el repositorio documenta el método completo (r=16, 194 filas, 8 épocas, entrenador propio), lo que lo convierte en una referencia reproducible para experimentos de especialización de modelos pequeños.
- Demostraciones educativas de cuantización GGUF: la presencia de 14 variantes de cuantización (desde F32 hasta Q1_0) permite comparar calidad y tamaño en un mismo modelo para ilustrar el impacto de la cuantización.
- Integración en entornos de inferencia compatibles con endpoints: el tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia estándar, útil para pruebas de integración con llama.cpp server.
- Investigación sobre sesgos y seguridad en modelos de personaje: el tono "mildly homicidal" del personaje lo hace útil como caso de estudio de comportamiento no deseado en asistentes conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Para un modelo de 1B parámetros en GGUF, las cuantizaciones Q4_K_M ocupan del orden de cientos de MB y las F16/F32 del orden de 2-4 GB, pero el tamaño exacto de los pesos no está confirmado en la información proporcionada.
- GPU recomendadas: no disponibles. El autor menciona uso en teléfonos (Q4_K_M) y ejecución con llama.cpp en CPU (`-t 4`), lo que sugiere que no requiere GPU dedicada.
- Cabe en GPU consumer: previsiblemente sí en cualquier GPU con unos pocos GB de VRAM, aunque no hay datos verificados.
- Opciones de despliegue: llama.cpp (`llama-cli -m v-Q4_K_M.gguf -c 2048 -t 4 --jinja`), y cualquier runtime compatible con GGUF (Ollama, llama.cpp server). vLLM y TGI no están confirmados para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| V-Murder-Drone-MiniCPM5-1B-GGUF | 1B (no verificado) | no disponible (ejemplo con 2048) | Apache 2.0 base; uso no comercial declarado | GGUF | Fan model de roleplay, 14 cuantizaciones |
| openbmb/MiniCPM5-1B (base) | 1B | no disponible | Apache 2.0 | safetensors (no confirmado) | Modelo base generalista sin especialización de personaje |
| Otros GGUF de 1B para roleplay | no disponible | no disponible | variable | GGUF | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo no oficial: no está afiliado ni respaldado por Glitch Productions; el personaje y la serie pertenecen a Glitch Productions.
- Restricción de uso comercial: aunque la licencia del modelo base es Apache 2.0, el autor declara explícitamente que se trata de una obra fan no comercial y que la retirará si Glitch Productions lo solicita.
- Riesgo de alucinación: al ser un fine-tune de 1B parámetros con solo 194 filas de entrenamiento, la fidelidad factual fuera del personaje no está garantizada.
- Sesgos y tono: el personaje tiene un registro "mildly homicidal" y sarcástico; no es adecuado para entornos profesionales o de atención al cliente sin filtros adicionales.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni longitud de contexto oficial; el ejemplo usa 2048 tokens.
- Cuantizaciones extremas (Q2_0, Q1_0): el propio autor advierte que la calidad se degrada ("for science").
- Sin benchmarks ni evaluaciones independientes publicadas.
- El recuento de parámetros no está verificado en el repositorio; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TreyPrograms/V-Murder-Drone-MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
