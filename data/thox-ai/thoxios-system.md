# Thox-ai/ThoxIOS-System

## Resumen
ThoxIOS-System es un paquete de configuracion y perfil de sistema publicado por Thox-ai sobre los pesos del modelo Qwen3-1.7B de Alibaba. No se trata de un modelo entrenado desde cero: el autor indica explicitamente que THOX no ha entrenado los pesos, sino que distribuye una configuracion (Modelfile de Ollama) con un perfil de sistema propio ("THOX iOS system profile") y un paquete de conocimiento versionado (THOX Knowledge Pack v0.1) sobre el modelo base de 1.7B parametros.

El objetivo declarado es servir como sustituto local y etiquetado del modelo de sistema on-device de Apple (Apple Foundation Models), cuyos pesos no se distribuyen. El modelo esta pensado para ejecucion en dispositivo (iOS, movil, edge) mediante llama.cpp y Ollama, en formato GGUF cuantizado Q4_K_M (1.36 GB), y esta orientado a un unico idioma: ingles.

Su relevancia practica es limitada pero concreta: demuestra un patron de empaquetado reproducible (perfil de sistema + disciplina de grounding + postura de enrutamiento de herramientas) sobre un modelo pequeno y abierto, con evaluaciones publicadas de razonamiento y de llamada a funciones. El repositorio contiene unicamente empaquetado y documentacion; el modelo ejecutable vive en Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B; detalles de atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 1.7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico tamano publicado, 1.36 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF / Ollama Modelfile (el repositorio contiene el Modelfile de 1,418 B y documentacion; el artefacto ejecutable se sirve via Ollama) |
| Modelo base | Qwen/Qwen3-1.7B |
| Tamano del repositorio | 0.0 GB (empaquetado y documentacion) |
| Hash del artefacto Ollama | SHA256 `3d0b790534fe4b79525fc3692950408dca41171676ed7e21db57af5c65ef6ab6` |

## Arquitectura y entrenamiento
ThoxIOS-System no entrena pesos nuevos. Hereda la arquitectura del transformer decoder-only de Qwen3-1.7B (modelo de la familia Qwen3, con soporte de modo de razonamiento mediante etiquetas think, segun la model card) y sobre ella aplica un perfil de sistema de THOX y el THOX Knowledge Pack v0.1. El autor declara que "THOX did not train these weights": la contribucion es de configuracion, disciplina de grounding y postura de enrutamiento de herramientas, no de preentrenamiento ni de ajuste fino.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre si el modelo base paso por RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales en el empaquetado (decodificacion especulativa, atencion lineal, etc.). El unico elemento tecnicamente reseñable es la evaluacion del comportamiento de llamada a herramientas: el modelo realiza llamadas nativas en el 99.3% de los 146 prompts de function calling, con un 48.6% de coincidencia exacta, y no emite llamada en el 100% de los 100 casos en los que ninguna herramienta aplica.

## Capacidades
- Generacion de texto en ingles con modo de razonamiento (etiquetas think) activado en las evaluaciones publicadas.
- Razonamiento matematico: 88.0% en GSM8K y 79.3% en MATH niveles 1-4 (sets de 150 items).
- Razonamiento de sentido comun y ciencia: 82.7% en ARC-Challenge.
- Llamada a funciones (tool calling) nativa: 99.3% de llamadas emitidas sobre 146 prompts; 48.6% de coincidencia exacta con la llamada esperada.
- Abstencion de llamada a herramienta cuando ninguna aplica: 100% en 100 casos evaluados.
- Perfil de sistema orientado a grounding y enrutamiento de herramientas, heredado del THOX iOS Model Kit.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- No se documentan capacidades de vision, audio ni agentes multi-paso mas alla del enrutamiento de herramientas.

## Casos de uso
- Asistente local en iOS o movil: con 1.36 GB en Q4_K_M y ejecucion via Ollama/llama.cpp, el modelo cabe en un telefono o dispositivo edge y puede atender consultas de razonamiento y matematicas sin conexion, lo que encaja con el enfoque local-first declarado.
- Enrutamiento de herramientas en un asistente personal: los resultados de function calling (99.3% de llamadas emitidas, 100% de abstención cuando no hay herramienta adecuada) lo hacen util como capa de seleccion de acciones en un asistente que decide si debe invocar una herramienta del sistema.
- Prototipado de perfiles de sistema: al ser un paquete de configuracion (Modelfile + perfil de sistema + knowledge pack) sobre un modelo abierto, sirve como plantilla para construir y evaluar perfiles propios sobre Qwen3-1.7B sin reentrenar.
- Evaluacion comparativa de configuraciones: el autor publica una bateria estandar (GSM8K, MATH L1-4, ARC-C, 146 prompts de tool calling, 100 de abstención) con seeds fijos, reutilizable para comparar cambios de prompt de sistema o de cuantizacion.
- Razonamiento matematico de baja latencia en edge: con 766 tokens de mediana en GSM8K y 1,442 en MATH, el modelo es adecuado para resolver problemas escolares de varios pasos en dispositivo, siempre que se acepte el coste de generacion largo del modo de razonamiento.
- Base para sustituto local de un modelo de sistema propietario: el caso de uso declarado es disponer de un stand-in descargable e inspeccionable con la misma postura de grounding y enrutamiento que el perfil de sistema de Apple, util para desarrollo y pruebas de integracion sin acceso a los pesos originales.

## Benchmarks y rendimiento
Evaluacion THOX estandar ejecutada el 2026-12-13 sobre el modelo publicado en Ollama, 150 items por set, ollama 0.40.22, modo de razonamiento activado, seed por item y prompt de sistema plano (se reemplaza el prompt de persona de la pagina). Margen aproximado de ±4 puntos a 150 items y ±7 a 50.

| Test | Base (Qwen3-1.7B) | ThoxIOS-System |
|---|---|---|
| GSM8K accuracy | no medido | 88.0% |
| MATH L1-4 accuracy | no medido | 79.3% |
| ARC-Challenge accuracy | no medido | 82.7% |
| Tool calls: llamada nativa emitida | no medido | 99.3% |
| Tool calls: coincidencia exacta | no medido | 48.6% |
| Sin llamada cuando ninguna herramienta aplica | no medido | 100.0% |
| GSM8K tokens medianos de respuesta | no medido | 766 |
| MATH tokens medianos de respuesta | no medido | 1,442 |
| ARC tokens medianos de respuesta | no medido | 554 |

Rendimiento de generacion: 24.37 tok/s en generacion de texto largo, medido el 2026-10-31 (condiciones detalladas en la seccion Evaluation de la model card, no reproducidas aqui). El autor advierte que la columna base no esta evaluada y que las cifras cercanas deben tratarse como empates.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1.4 GB para el unico archivo publicado (GGUF Q4_K_M de 1.36 GB) mas el overhead de contexto y runtime de llama.cpp/Ollama.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el autor menciona "THOX devices PC / GPU" sin detallar.
- GPU de consumo: por tamano (1.7B en Q4_K_M) cabe en practicamente cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superiores) y en Apple Silicon; no hay mediciones publicadas por modelo.
- Despliegue: Ollama (`ollama run Thox-ai/thox-ios-system`), probado con ollama 0.40.22; llama.cpp por el formato GGUF; el autor no documenta vLLM ni TGI.
- Latencia y throughput: 24.37 tok/s en generacion larga (medido el 2026-10-31). No hay datos de latencia por peticion ni de throughput en lote.
- Ajuste a dispositivo: la model card indica explicitamente "Not sized for THOX devices: device fit not measured yet", es decir, no se ha medido el encaje en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxIOS-System | 1.7B | no disponible | GSM8K 88.0%, MATH L1-4 79.3%, ARC-C 82.7%; tool calls 99.3% nativas / 48.6% exactas | Apache-2.0 | GGUF Q4_K_M en Ollama |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible | no medido en la evaluacion THOX | Apache-2.0 | Pesos abiertos en Hugging Face |
| Apple Foundation Models (on-device) | no disponible | no disponible | no disponible | propietaria, gestionada por Apple | sin pesos descargables |
| Otros modelos de ~1-2B en GGUF (p. ej. familias Llama o Gemma de ese tamano) | ~1-2B | no disponible | no disponible en la informacion proporcionada | variable | GGUF en Hugging Face / Ollama |

La comparativa directa con el base Qwen3-1.7B no es posible porque el autor no ha evaluado la columna base. Frente a Apple Foundation Models, la diferencia clave es que ThoxIOS-System es un sustituto etiquetado, no afiliado a Apple y no cualificado para dispositivo.

## Limitaciones y advertencias
- No es un modelo entrenado: es un empaquetado de configuracion sobre Qwen3-1.7B; cualquier mejora atribuible al "perfil THOX" no esta aislada frente al modelo base, que no se ha evaluado.
- El nombre y la presentacion pueden sugerir relacion con Apple; el autor declara explicitamente que no son pesos de Apple, que no hay afiliacion y que no esta cualificado para dispositivo.
- Solo ingles: el campo `language` es `en`; no hay soporte multilingue documentado.
- Longitud de contexto no disponible; no se debe asumir una ventana concreta sin consultar el modelo base.
- Riesgo de alucinacion no cuantificado; la evaluacion de tool calling muestra un 48.6% de coincidencia exacta, lo que implica que mas de la mitad de las llamadas no coinciden exactamente con la esperada aunque se emitan.
- Evaluaciones con sets pequenos (150 items, ±4 puntos; 50 items, ±7 puntos) y en un unico PC; el autor recomienda tratar cifras cercanas como empates.
- Las afirmaciones de la seccion "About this model" proceden de una tarjeta anterior y no se han vuelto a medir.
- Encaje en dispositivo THOX no medido ("device fit not measured yet").
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe verificar las obligaciones de atribucion del modelo base Qwen3-1.7B.
- Repositorio de 0.0 GB: no contiene pesos; requiere descargar el artefacto desde Ollama.

## Enlaces
- Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-System
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Ejecucion via Ollama: `ollama run Thox-ai/thox-ios-system`
- Recursos graficos de la model card (badges, diagramas y graficas): https://huggingface.co/Thox-ai/ThoxIOS-System/resolve/main/assets/thox-ios-system-badges.png, https://huggingface.co/Thox-ai/ThoxIOS-System/resolve/main/assets/thox-ios-system-stack.png, https://huggingface.co/Thox-ai/ThoxIOS-System/resolve/main/assets/thox-ios-system-accuracy.png, https://huggingface.co/Thox-ai/ThoxIOS-System/resolve/main/assets/thox-ios-system-tools.png, https://huggingface.co/Thox-ai/ThoxIOS-System/resolve/main/assets/thox-ios-system-tokens.png
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
