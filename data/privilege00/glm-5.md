# privilege00/GLM-5

## Resumen

GLM-5 es un modelo de lenguaje de gran escala de tipo mezcla de expertos (MoE) desarrollado por Z.ai (Zhipu AI), publicado en Hugging Face bajo el identificador privilege00/GLM-5. Con 744.000 millones de parametros totales y 40.000 millones activos, esta disenado especificamente para tareas de ingenieria de sistemas complejos y flujos agenticos de largo horizonte. Supone un salto respecto a GLM-4.5 (355.000 millones totales, 32.000 millones activos) y amplia el preentrenamiento de 23 a 28,5 billones de tokens.

La innovacion tecnica principal es la integracion de DeepSeek Sparse Attention (DSA), que reduce de forma notable el coste de despliegue manteniendo la capacidad de contexto largo. Ademas, el modelo se entrena con slime, una infraestructura de RL asincrona que mejora el rendimiento del postentrenamiento. Segun la model card, alcanza el mejor rendimiento entre los modelos de codigo abierto en razonamiento, generacion de codigo y tareas agenticas, acercandose a modelos frontera propietarios como Claude Opus 4.5, Gemini 3 Pro y GPT-5.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeepSeek Sparse Attention (DSA); tipo `glm_moe_dsa` |
| Parametros totales | 744.000 millones (753.864.139.008 segun metadatos del Hub) |
| Parametros activos | 40.000 millones |
| Longitud de contexto | No disponible de forma explicita; las evaluaciones usan hasta 202.752 tokens en tareas con herramientas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

GLM-5 es un transformer de tipo mezcla de expertos con 744.000 millones de parametros totales y 40.000 millones activos por token. Incorpora DeepSeek Sparse Attention (DSA), un mecanismo de atencion dispersa que reduce el coste computacional y de despliegue sin sacrificar la ventana de contexto largo. El preentrenamiento se realizo sobre 28,5 billones de tokens, frente a los 23 billones de GLM-4.5.

El postentrenamiento se apoya en slime, una infraestructura de aprendizaje por refuerzo asincrona desarrollada por THUDM que aumenta el throughput de entrenamiento y permite iteraciones de ajuste mas granulares. La model card no detalla la composicion exacta del dataset ni si se emplearon tecnicas concretas como RLHF o DPO, aunque el uso de RL se menciona de forma explicita. El modelo esta orientado a tareas agenticas y de ingenieria de sistemas, con un enfasis claro en razonamiento de multiples pasos y uso de herramientas.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento avanzado de multiples pasos, con resultados destacados en HLE, AIME, HMMT e IMOAnswerBench.
- Generacion y resolucion de codigo en entornos reales (SWE-bench Verified y Multilingual, Terminal-Bench 2.0).
- Uso de herramientas y function calling, con evaluaciones en MCP-Atlas, Tool-Decathlon y τ²-Bench.
- Capacidades agenticas de largo horizonte: navegacion web (BrowseComp), tareas de ciberseguridad (CyberGym) y simulacion de negocio (Vending Bench 2).
- Modo de razonamiento con generacion extensa: las evaluaciones usan hasta 131.072 tokens de generacion y 202.752 de contexto.
- Soporte multilingue limitado a ingles y chino segun los metadatos.
- No se mencionan capacidades de vision, audio ni otros modalidades.

## Casos de uso

- Ingenieria de software automatizada: con un 77,8% en SWE-bench Verified y 73,3% en SWE-bench Multilingual, el modelo puede resolver incidencias reales en repositorios, generar parches y ejecutar pruebas dentro de pipelines de CI/CD mediante tool calling.
- Agentes de terminal y automatizacion de sistemas: su 56,2-61,1% en Terminal-Bench 2.0 lo hace adecuado para tareas de administracion de sistemas, scripting y depuracion en entornos de linea de comandos.
- Atencion al cliente y asistentes conversacionales: el soporte de conversacion multi-turno y su rendimiento en τ²-Bench (89,7) permiten gestionar dialogos complejos con uso de herramientas y contexto largo.
- Investigacion web y recuperacion de informacion: con 62,0 en BrowseComp (75,9 con gestion de contexto), puede orquestar busquedas, sintetizar fuentes y responder preguntas complejas con citas.
- Razonamiento matematico y cientifico: resultados de 92,7 en AIME 2026 I, 96,9 en HMMT y 86,0 en GPQA-Diamond lo hacen util para tutoria, resolucion de problemas y analisis tecnico.
- Agentes de automatizacion de negocio: su rendimiento en Vending Bench 2 ($4.432,12) indica capacidad para tomar decisiones economicas y gestionar flujos de negocio simulados.
- Ciberseguridad y analisis de vulnerabilidades: el 43,2 en CyberGym sugiere utilidad en tareas de auditoria y deteccion de fallos de seguridad, siempre con supervision humana.
- Generacion de codigo en produccion: la licencia MIT y el soporte de transformers facilitan su integracion en herramientas de desarrollo y asistentes de programacion.

## Benchmarks y rendimiento

| Benchmark | GLM-5 | GLM-4.7 | DeepSeek-V3.2 | Kimi K2.5 | Claude Opus 4.5 | Gemini 3 Pro | GPT-5.2 (xhigh) |
|---|---|---|---|---|---|---|---|
| HLE | 30,5 | 24,8 | 25,1 | 31,5 | 28,4 | 37,2 | 35,4 |
| HLE (con herramientas) | 50,4 | 42,8 | 40,8 | 51,8 | 43,4* | 45,8* | 45,5* |
| AIME 2026 I | 92,7 | 92,9 | 92,7 | 92,5 | 93,3 | 90,6 | - |
| HMMT nov. 2025 | 96,9 | 93,5 | 90,2 | 91,1 | 91,7 | 93,0 | 97,1 |
| IMOAnswerBench | 82,5 | 82,0 | 78,3 | 81,8 | 78,5 | 83,3 | 86,3 |
| GPQA-Diamond | 86,0 | 85,7 | 82,4 | 87,6 | 87,0 | 91,9 | 92,4 |
| SWE-bench Verified | 77,8 | 73,8 | 73,1 | 76,8 | 80,9 | 76,2 | 80,0 |
| SWE-bench Multilingual | 73,3 | 66,7 | 70,2 | 73,0 | 77,5 | 65,0 | 72,0 |
| Terminal-Bench 2.0 (Terminus 2) | 56,2 / 60,7† | 41,0 | 39,3 | 50,8 | 59,3 | 54,2 | 54,0 |
| Terminal-Bench 2.0 (Claude Code) | 56,2 / 61,1† | 32,8 | 46,4 | - | 57,9 | - | - |
| CyberGym | 43,2 | 23,5 | 17,3 | 41,3 | 50,6 | 39,9 | - |
| BrowseComp | 62,0 | 52,0 | 51,4 | 60,6 | 37,0 | 37,8 | - |
| BrowseComp (con gestion de contexto) | 75,9 | 67,5 | 67,6 | 74,9 | 67,8 | 59,2 | 65,8 |
| BrowseComp-Zh | 72,7 | 66,6 | 65,0 | 62,3 | 62,4 | 66,8 | 76,1 |
| τ²-Bench | 89,7 | 87,4 | 85,3 | 80,2 | 91,6 | 90,7 | 85,5 |
| MCP-Atlas (set publico) | 67,8 | 52,0 | 62,2 | 63,8 | 65,2 | 66,6 | 68,0 |
| Tool-Decathlon | 38,0 | 23,8 | 35,2 | 27,8 | 43,5 | 36,4 | 46,3 |
| Vending Bench 2 | $4.432,12 | $2.376,82 | $1.034,00 | $1.198,46 | $4.967,06 | $5.478,16 | $3.591,33 |

Notas de evaluacion: HLE y tareas de razonamiento se evaluan con generacion maxima de 131.072 tokens (`temperature=1.0, top_p=0.95`) y juez GPT-5.2 (medium); HLE con herramientas usa contexto de 202.752 tokens. SWE-bench se ejecuta con OpenHands (`temperature=0.7`). Los asteriscos indican puntuaciones del conjunto completo; la daga (†) indica version verificada de Terminal-Bench 2.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 744.000 millones de parametros totales, la inferencia en precision completa requiere varios cientos de GB de memoria; en cuantizacion de 4 bits se estima del orden de 400 GB, aunque no se ha publicado una cifra oficial.
- GPU recomendadas: no disponible. Por el tamano del modelo, se requiere un cluster multi-GPU de gama empresarial (H100, H200 o A100 de 80 GB en configuraciones multiples); no cabe en GPUs de consumo.
- Cabe en GPU de consumo: no.
- Opciones de despliegue: transformers (formato safetensors); la model card no detalla soporte para vLLM, llama.cpp, Ollama o TGI. Se ofrece tambien acceso via API en Z.ai.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5 | 744B totales / 40B activos | Hasta 202.752 tokens en evaluaciones | MIT | SWE-bench Verified 77,8; HLE 30,5 | Hugging Face y API Z.ai |
| GLM-4.7 | No disponible | No disponible | No disponible | SWE-bench Verified 73,8; HLE 24,8 | No disponible |
| DeepSeek-V3.2 | No disponible | No disponible | No disponible | SWE-bench Verified 73,1; HLE 25,1 | No disponible |
| Kimi K2.5 | No disponible | No disponible | No disponible | SWE-bench Verified 76,8; HLE 31,5 | No disponible |
| Claude Opus 4.5 | Propietario | No disponible | Propietaria | SWE-bench Verified 80,9; HLE 28,4 | API comercial |
| Gemini 3 Pro | Propietario | No disponible | Propietaria | SWE-bench Verified 76,2; HLE 37,2 | API comercial |
| GPT-5.2 (xhigh) | Propietario | No disponible | Propietaria | SWE-bench Verified 80,0; HLE 35,4 | API comercial |

GLM-5 destaca como el mejor modelo de codigo abierto en varias categorias agenticas (BrowseComp, τ²-Bench, CyberGym) y se acerca a los modelos frontera propietarios, con la ventaja de su licencia MIT.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse principalmente en ingles y chino, puede presentar sesgos culturales y linguisticos en otros idiomas.
- Riesgo de alucinacion: como todo LLM de gran escala, puede generar contenido plausible pero incorrecto; se recomienda verificacion en tareas criticas.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no se especifica de forma explicita en la model card.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque conviene revisar los terminos de los pesos y del modelo base.
- Caveats para produccion: el modelo es de gran tamano (744B) y requiere infraestructura multi-GPU; el repo pesa 1507,8 GB. No se documentan opciones de cuantizacion ni despliegue optimizado. Los benchmarks se han ejecutado con prompts y configuraciones especificos que pueden no reproducirse en produccion.
- La model card cita resultados de modelos propietarios y de terceros; algunos valores marcados con asterisco o daga corresponden a conjuntos o versiones distintas, lo que dificulta la comparacion directa.

## Enlaces

- Hugging Face: https://huggingface.co/privilege00/GLM-5
- Paper: https://huggingface.co/papers/2602.15763
- Blog tecnico: https://z.ai/blog/glm-5
- GitHub: https://github.com/zai-org/GLM-5
- API Z.ai: https://docs.z.ai/guides/llm/glm-5
- Chat: https://chat.z.ai
- Infraestructura RL slime: https://github.com/THUDM/slime
- Discord: https://discord.gg/QR7SARHRxK
- Comunidad WeChat: https://raw.githubusercontent.com/zai-org/GLM-5/refs/heads/main/resources/wechat.png
