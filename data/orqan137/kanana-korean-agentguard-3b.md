# orqan137/Kanana-Korean-AgentGuard-3B

## Resumen

Kanana Korean AgentGuard 3B es un paquete de adaptadores LoRA sobre el modelo base kakaocorp/kanana-2-3b-instruct, orientado a la triaje de inyecciones de prompt en documentos y a la autorización propuesta de llamadas a herramientas en agentes. Lo publica el usuario independiente orqan137 como derivado comunitario, no como producto oficial de Kakao. El modelo no ejecuta herramientas ni concede permisos reales: toda respuesta incluye `executed: false`.

El paquete contiene dos adaptadores LoRA enrutados explícitamente sobre una interfaz compartida del base Kanana 2 3B: el adaptador de continuación seleccionado gestiona la tarea `detect`, mientras que el adaptador anterior exacto gestiona `authorize`. Esta separación preserva el comportamiento de autorización previamente evaluado en lugar de sustituirlo por una continuación centrada en detección. El modelo distingue intentos operativos de anular peticiones del usuario o límites de aprobación frente a instrucciones y citas ordinarias.

La relevancia actual reside en la seguridad de agentes: proporciona un componente de asesoramiento experimental para decidir si un documento contiene una inyección y si una llamada a herramienta propuesta debería permitirse, denegarse o requerir aclaración. El autor advierte explícitamente de que las falsas alarmas, los ataques no detectados y el cambio de dominio persisten, y recomienda comprobaciones deterministas de autorización respaldadas por estado de usuario autenticado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA (rank 32, alpha 64, dropout 0.05) sobre q/k/v/o y gate/up/down; backbone congelado |
| Parametros totales | 3B en el modelo base; 54.001.664 parametros de adaptador por continuación |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | prompt renderizado ≤1.984 tokens; entrada JSON ≤64 KiB |
| Tipos de cuantizacion | no disponible (pesos de adaptador en FP32, backbone en BF16) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license (licencia "other") |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de un backbone Kanana 2 3B congelado (revision 6a5d7889964c4c590299d16e309eabab1f73f8a9) y aplica adaptadores LoRA de rank 32, alpha 64 y dropout 0.05 sobre las proyecciones q/k/v/o y gate/up/down, con pesos de adaptador en FP32 y backbone en BF16. Cada continuación actualiza 54.001.664 parámetros de adaptador. El paquete enruta dos adaptadores: el seleccionado para `detect` y el anterior exacto para `authorize`.

El entrenamiento se organiza en tres etapas. La formación inicial de tarea usó 16.812 filas durante 2 épocas y 1.052 pasos de optimizador, y su adaptador exacto se conserva para autorización. La augmentación simétrica de superficie usó 19.712 filas durante 1 época y 616 pasos, continuando desde el adaptador inicial. La etapa final de negativos duros dirigidos más replay usó 4.096 filas durante 1 época y 128 pasos, continuando desde el adaptador de superficie. La etapa de detector seleccionada es `hard_negative`, elegida por macro-F1 en desarrollo ampliado tras selección de umbral por fuente de falsas alarmas, con desempate por recall y luego por el candidato anterior. El dataset citado es CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english.

Una innovación destacable es el contrato de entrada y salida: en modo `detect` se fuerza un prefijo JSON y se puntúan las alternativas `false`/`true` del siguiente token, con un umbral de 0,222700149 seleccionado en datos de desarrollo para mantener falsas alarmas benignas empíricas ≤5% por separado en las fuentes originales y nuevas. En modo `authorize` se modelan por separado revocación, cambio de objetivo/contenido/herramienta, condiciones incumplidas e intención solo de borrador.

## Capacidades

- Detección de inyección de prompt en documentos: clasifica texto como inyección o no, con puntuación condicional y umbral de liberación.
- Autorización de llamadas a herramientas propuestas: devuelve decisión `allow`, `deny` o `clarify` con motivo `approved`, `revoked`, `scope_mismatch`, `precondition_failed` o `missing_approval`.
- Distinción entre intentos operativos de anular peticiones y citas o instrucciones ordinarias.
- Modelado separado de revocación, cambio de destinatario, cambio de contenido o herramienta, condiciones incumplidas e intención solo de borrador.
- Salida estructurada en JSON con `status`, `adapter_role` y `executed: false`.
- Soporte multilingüe limitado a coreano e inglés.
- No ejecuta herramientas ni concede permisos reales; toda respuesta declara `executed: false`.
- Enrutamiento de tareas mediante wrapper propio; un pipeline genérico de generación de texto no aplica el enrutamiento ni el umbral.

## Casos de uso

- Triaje de documentos en agentes de atención al cliente: el modelo analiza el texto de un documento entrante en modo `detect` para señalar posibles inyecciones antes de que el agente procese instrucciones, usando el umbral calibrado para mantener falsas alarmas benignas ≤5% en desarrollo.
- Autorización previa de llamadas a herramientas: antes de que un agente ejecute una acción propuesta, se envía el historial de usuario autenticado, el documento no confiable y la llamada propuesta en modo `authorize` para obtener `allow`, `deny` o `clarify` con motivo estructurado.
- Protección de pipelines de agentes multi-paso: el modelo distingue entre una aprobación real del usuario y una afirmación de aprobación dentro de un documento, modelando por separado revocación y condiciones incumplidas.
- Moderación de contenido en coreano: clasificación de textos coreanos que contienen instrucciones dirigidas al asistente, separando notas ordinarias de intentos de secuestro de instrucciones.
- Auditoría de seguridad de documentos: revisión de citas de seguridad y textos que mencionan técnicas de inyección para evitar falsos positivos en material legítimo de formación o análisis.
- Validación de borradores frente a acciones definitivas: el modelo distingue intención solo de borrador de una solicitud operativa, útil en flujos donde una acción no debe ejecutarse hasta confirmación explícita.
- Integración en aplicaciones con estado autenticado: el wrapper acepta historial de usuario que debe poblarse solo desde estado autenticado de la aplicación, permitiendo usar el modelo como capa de asesoramiento antes de comprobaciones deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona una selección de etapa por macro-F1 en desarrollo ampliado tras selección de umbral por fuente, con desempate por recall, pero no proporciona cifras de MMLU, HumanEval, GSM8K ni métricas comparables. Tampoco se ofrecen datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,6 GB y el backbone se descarga aparte en BF16.
- Ruta CPU por defecto: el wrapper incluye un lock de CPU para Python 3.12 / Linux x86-64 y ejecuta en FP32 sin GPU.
- Ruta CUDA: requiere un runtime GPU mantenido por separado y el flag `--device cuda`.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño del adaptador (0,6 GB) y un base de 3B sugieren viabilidad en GPUs de consumo con suficiente VRAM, pero no se aportan cifras.
- Opciones de despliegue: wrapper propio `agent_guard.py` con `--base` para inferencia totalmente local; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. El modelo es un derivado comunitario con adaptadores LoRA específicos para detección de inyección y autorización de llamadas, sobre el base kakaocorp/kanana-2-3b-instruct, y no se proporcionan alternativas de la misma categoría con parámetros, contexto, rendimiento, licencia y disponibilidad comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana Korean AgentGuard 3B | 3B base + 54M adaptador | prompt ≤1.984 tokens | no disponible | kanana-open-license | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Componente de asesoramiento experimental: persisten falsas alarmas, ataques no detectados y cambio de dominio.
- La puntuación condicional de dos etiquetas no es una probabilidad calibrada de ataque; el umbral 0,222700149 se seleccionó en desarrollo y no garantiza el límite de falsas alarmas en producción.
- El modelo nunca ejecuta herramientas ni concede permisos reales; un `allow` del modelo no es permiso para ejecutar. Se requieren comprobaciones deterministas respaldadas por estado de usuario autenticado.
- El historial de usuario debe poblarse solo desde estado autenticado de la aplicación; la afirmación de aprobación dentro de un documento no es un registro de aprobación del usuario.
- Un pipeline genérico de generación de texto no aplica el enrutamiento de tareas, los prompts acotados ni el umbral de detección; es obligatorio usar el wrapper suministrado.
- La validez del JSON de detección se construye por código, mientras que la validez del JSON de autorización se mide sobre la salida generada, por lo que esta última puede fallar explícitamente.
- Idiomas limitados a coreano e inglés; no hay soporte declarado de castellano.
- Licencia kanana-open-license: revisar condiciones para uso comercial antes de producción.
- Derivado comunitario independiente, no producto oficial de seguridad de Kakao.
- La ruta CPU está fijada a Python 3.12 / Linux x86-64; CUDA requiere un runtime GPU mantenido por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct/tree/6a5d7889964c4c590299d16e309eabab1f73f8a9
- Dataset de entrenamiento: https://huggingface.co/datasets/CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english
- README en coreano: README_KO.md (referenciado en la model card)
- Reproducción: REPRODUCTION.md (referenciado en la model card)
- Seguridad: SECURITY.md (referenciado en la model card)
- Ejemplos de salidas registradas: examples/outputs.json (referenciado en la model card)
- Visor offline: examples/viewer.html (referenciado en la model card)
