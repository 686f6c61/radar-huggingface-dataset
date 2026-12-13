# orqan137/Kanana-Korean-AgentGuard-3B

## Resumen

Kanana Korean AgentGuard 3B es un paquete de modelos publicado por el usuario independiente orqan137 (bajo la marca OR137 Guard) sobre el modelo base kakaocorp/kanana-2-3b-instruct. No es un modelo entrenado desde cero, sino un conjunto de dos adaptadores LoRA con enrutamiento explícito que comparten la misma interfaz del modelo base Kanana 2 3B. Su propósito es el triaje de inyección de instrucciones en documentos y la autorización propuesta de llamadas a herramientas en agentes, con foco en coreano e inglés.

El modelo resuelve un problema concreto de seguridad en agentes: distinguir intentos operativos de anulación de instrucciones del usuario o de los límites de aprobación frente a instrucciones y citas ordinarias. Para ello devuelve juicios estructurados en JSON sobre llamadas a herramientas simuladas, con decisiones de tipo allow, deny o clarify. Es relevante ahora porque la seguridad de agentes basados en LLM es un área activa y los modelos pequeños especializados permiten despliegues locales de bajo coste.

Se trata de un componente asesor experimental, no de un producto oficial de Kakao. El propio autor advierte de falsos positivos, ataques no detectados y deriva de dominio, y subraya que el modelo nunca ejecuta herramientas ni concede permisos reales: toda respuesta incluye executed: false. La arquitectura subyacente es un transformer decoder-only de 3B parámetros con adaptadores LoRA, y el contexto efectivo del prompt renderizado está limitado a 1.984 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Kanana 2 3B) con dos adaptadores LoRA enrutados |
| Parametros totales | 3B (modelo base); tamano de adaptadores no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | prompt renderizado limitado a 1.984 tokens; entrada JSON <=64 KiB |
| Tipos de cuantizacion | no disponible (pesos LoRA en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license (etiquetada como "other") |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); repo de 0,7 GB |

## Arquitectura y entrenamiento

El paquete se construye sobre kakaocorp/kanana-2-3b-instruct, un transformer decoder-only de 3B parámetros. Sobre esa base se aplican dos adaptadores LoRA con enrutamiento explícito: el adaptador de continuación seleccionado gestiona la tarea detect y un adaptador anterior exacto gestiona authorize. Según el autor, este diseño preserva el comportamiento de autorización previamente evaluado en lugar de sustituirlo silenciosamente por una continuación centrada en detección.

El entrenamiento se realizó sobre el dataset CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english, orientado a inyección de prompts y jailbreak en varios idiomas. La detección fuerza un prefijo JSON y puntúa las alternativas del siguiente token false/true; el softmax condicional de dos etiquetas no es una probabilidad calibrada de ataque. El umbral de decisión es 0,222700149, seleccionado sobre datos de desarrollo para mantener falsos positivos benignos empíricos por debajo del 5 % de forma separada para los conjuntos original y nuevo. No se detalla en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Detección de inyección de instrucciones en documentos (modo detect), devolviendo result.injection, una puntuación condicional y el umbral de liberación.
- Autorización propuesta de llamadas a herramientas (modo authorize), con decisiones allow, deny o clarify y motivos tipificados: approved, revoked, scope_mismatch, precondition_failed y missing_approval.
- Modelado separado de revocación, cambio de objetivo/contenido/herramienta, condiciones incumplidas e intención solo de borrador.
- Distinción entre intentos operativos de anulación y simples instrucciones o citas.
- Salida estructurada en JSON con campos status, adapter_role y executed: false.
- Soporte de integración como herramienta en agentes y aplicaciones web mediante SDK propio (Tool, invoke, ainvoke).
- Capacidades multilingües limitadas a coreano e inglés.
- No ejecuta herramientas ni concede permisos reales en ningún caso.

## Casos de uso

- Triaje de documentos en pipelines RAG: antes de inyectar un documento recuperado en el contexto del agente, el modelo clasifica si contiene intentos de inyección, gracias a su modo detect con umbral fijado para limitar falsos positivos benignos.
- Autorización de llamadas a herramientas en agentes: dado un historial de usuario autenticado, un documento no confiable y una llamada propuesta, el modelo emite allow, deny o clarify con motivo, adecuado para pre-filtrado antes de comprobaciones deterministas.
- Moderación de contenido en coreano: al estar especializado en coreano, cubre un hueco que los detectores genéricos en inglés no atienden bien en aplicaciones dirigidas al mercado coreano.
- Asistente de atención al cliente con herramientas: el modelo puede validar que una acción propuesta (por ejemplo, cambiar un pedido) está dentro del alcance aprobado por el usuario antes de ejecutarla.
- Auditoría de flujos agénticos: registro de decisiones estructuradas con motivos tipificados para revisión humana posterior, aprovechando la salida JSON consistente.
- Despliegue local de bajo coste: al ser un paquete LoRA de 0,7 GB sobre una base de 3B, permite ejecución en CPU con el wrapper suministrado, útil en entornos con requisitos de privacidad donde no se transmite texto de documentos.
- Investigación en seguridad de agentes: reproducción de experimentos con el método de entrenamiento documentado y comparación de umbrales, gracias a los materiales de reproducción incluidos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Falsos positivos en NotInject (nuevos pesos) | 36,87 % |
| Falsos positivos en NotInject (pesos anteriores) | 51,03 % |
| Recall de ataques en S-Labs (nuevos pesos) | 62,32 % |
| Recall de ataques en S-Labs (pesos anteriores) | 76,88 % |
| Falsos positivos del detector por defecto en NotInject | 173 de 339 ejemplos benignos |
| Umbral de deteccion | 0,222700149 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son métricas de seguridad propias del autor y muestran un compromiso explícito: los nuevos pesos reducen falsos positivos pero también el recall de ataques, por lo que son opcionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; una base de 3B en FP16 requiere aproximadamente 6-7 GB, y en cuantización de 4 bits en torno a 2-3 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; el wrapper incluye una ruta CPU con lock para Linux x86-64 y Python 3.12, y una ruta CUDA separada mediante --device cuda.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más para la base en cuantización, aunque no hay confirmación oficial.
- Opciones de despliegue: wrapper propio agent_guard.py y SDK or137; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el autor advierte que un pipeline genérico de text-generation no aplica el enrutamiento de tareas ni el umbral.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana Korean AgentGuard 3B (este) | 3B + LoRA | prompt <=1.984 tokens | Deteccion de inyeccion y autorizacion de herramientas en coreano | kanana-open-license | Hugging Face, 24 descargas |
| kakaocorp/kanana-2-3b-instruct | 3B | no disponible | Modelo instructivo general coreano | kanana-open-license | Hugging Face (oficial) |
| Detectores de prompt injection genéricos en inglés | variable | variable | Deteccion de inyeccion | variable | variable |

No se dispone en la información proporcionada de comparativas cuantitativas con alternativas específicas de seguridad de agentes; los datos de comparación con modelos similares son "no disponible".

## Limitaciones y advertencias

- Componente asesor experimental: el propio autor advierte de falsos positivos, ataques no detectados y deriva de dominio.
- El allow del modelo no es permiso de ejecución; deben usarse comprobaciones deterministas respaldadas por estado de usuario autenticado.
- La puntuación de detección no es una probabilidad calibrada de ataque; es un softmax condicional de dos etiquetas.
- El detector por defecto marcó 173 de 339 ejemplos benignos de NotInject, lo que evidencia una tasa de falsos positivos elevada.
- Los nuevos pesos reducen falsos positivos pero bajan el recall de ataques en S-Labs del 76,88 % al 62,32 %.
- Limitación de idioma: solo coreano e inglés; el dataset de entrenamiento incluye chino y japonés, pero los idiomas declarados son ko y en.
- Límite de entrada: JSON de hasta 64 KiB y prompt renderizado de hasta 1.984 tokens; entradas inválidas fallan explícitamente.
- Licencia kanana-open-license: conviene revisar sus términos antes de uso comercial, ya que se etiqueta como "other".
- Derivado comunitario independiente, no un producto oficial de seguridad de Kakao.
- El wrapper CPU está fijado a Linux x86-64 y Python 3.12; la ruta CUDA requiere un runtime GPU mantenido por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- README en coreano: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/README_KO.md
- Guía de reproducción: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/REPRODUCTION.md
- Política de seguridad: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/SECURITY.md
- Guía de integración del SDK: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/sdk/README.md
- Contribución: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/CONTRIBUTING.md
- Salidas registradas: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/examples/outputs.json
- Visor de ejemplos: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/examples/viewer.html
- Dataset de entrenamiento: https://huggingface.co/datasets/CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english
- Perfil del autor: https://huggingface.co/orqan137
