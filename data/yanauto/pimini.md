# yanauto/PiMini

## Resumen

PiMini es un proyecto de investigación en fase temprana (diciembre de 2026) publicado por el usuario yanauto en Hugging Face bajo licencia Apache-2.0. No se trata de un modelo entrenado con pesos publicados, sino de un repositorio que documenta el diseño de un asistente local ligero orientado a ejecutarse en equipos de consumo: Macs de 16-32 GB de RAM y PCs con GPU de 12-16 GB de VRAM. El objetivo declarado es reducir el sobrecoste de arranque de los frameworks de agentes (que según el autor consumen entre 10.000 y 14.000 tokens solo para inicializarse) y evitar el envío de datos privados a la nube.

El proyecto propone un arnés de agente minimalista de estilo `pi`, con carga y descarga dinámica del modelo para liberar RAM, sandboxing del sistema operativo y puertas de aprobación explícitas antes de ejecutar acciones peligrosas. Como capa de fiabilidad, plantea verificaciones de grounding aplicadas por código (comprobación de recibos de ejecución de herramientas, citas exactas contra ficheros locales y trazabilidad de la memoria almacenada) en lugar de confiar en que un modelo pequeño no alucine.

La parte de modelos propone ajustes finos sobre modelos Qwen de tercera y cuarta generación (Qwen3.5-9B para 16 GB de RAM y una versión podada de Qwen4-35B-A3B para 32 GB de Mac y GPU de 16 GB), especializados en tareas cotidianas acotadas y no en programación pesada ni chat abierto. En el momento de redactar esta ficha no hay pesos, adaptadores ni cuantizaciones GGUF subidos al repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el proyecto no publica pesos; los modelos base propuestos son Qwen3.5-9B y Qwen4-35B-A3B, este ultimo MoE) |
| Parametros totales | No disponible (modelo base propuesto: 9B en la variante para 16 GB de RAM; 35B en la variante podada para 32 GB) |
| Parametros activos | No disponible (la variante Qwen4-35B-A3B es MoE con 3B activos segun su nomenclatura, dato no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona que se subiran cuantizaciones GGUF de forma progresiva) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (no hay pesos subidos; se mencionan adaptadores y GGUF como publicaciones futuras) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo en si, porque el repositorio no contiene pesos entrenados. Lo que se documenta es el diseno del sistema completo: un arnes de agente minimalista con sobrecoste de prompt muy bajo en el primer turno, descarga del modelo en reposo para mantener la RAM libre, sandboxing a nivel de sistema operativo y aprobaciones duras antes de ejecutar operaciones arriesgadas. Sobre esa base se propone afinar modelos Qwen pequenos para tareas diarias acotadas.

El entrenamiento planificado se apoya en ajuste fino de modelos Qwen3.5-9B y de una variante podada de Qwen4-35B-A3B. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplean tecnicas de RLHF o DPO. Como innovacion tecnica destacable, el proyecto incide en las comprobaciones de grounding aplicadas por codigo (verificacion de recibos de ejecucion de herramientas, validacion de citas literales contra ficheros locales y trazabilidad del origen de las entradas de memoria) como alternativa a confiar en la fidelidad del modelo pequeno.

## Capacidades

- Generacion de texto orientada a tareas cotidianas acotadas, no a chat abierto ni programacion pesada.
- Soporte de uso de herramientas (tool use / function calling) como eje central del diseno, con recibos de ejecucion verificables por codigo.
- Ejecucion de agentes con aprobaciones explicitas antes de acciones arriesgadas y sandboxing del sistema operativo.
- Gestion de ficheros locales y rutinas diarias sobre la propia maquina, sin enviar datos privados a la nube.
- Memoria persistente con trazabilidad del origen de cada entrada almacenada.
- Multilingue limitado a ingles y chino.
- No se documentan capacidades de vision, audio, modo de razonamiento extendido ni decodificacion especulativa.

## Casos de uso

- Asistente local 24/7 en un Mac de 16-32 GB: el modelo se descarga en reposo para no ocupar RAM ni activar los ventiladores, y se recarga bajo demanda cuando llega una peticion, lo que permite tenerlo residente todo el dia sin penalizar el resto del sistema.
- Gestion de ficheros personales con privacidad: busqueda, resumen y clasificacion de documentos locales sin salida a la nube, con verificacion de citas literales contra los ficheros originales para reducir alucinaciones.
- Automatizacion de rutinas del sistema operativo: el arnes ejecuta comandos y scripts bajo sandboxing y con puertas de aprobacion, adecuado para tareas repetitivas de mantenimiento en la maquina del usuario.
- Agente de bajo coste en prompt: al reducir el sobrecoste de arranque frente a los 10.000-14.000 tokens de los frameworks habituales, encaja en flujos donde el presupuesto de contexto es escaso o donde se lanzan muchas invocaciones cortas.
- Prototipado de investigacion sobre grounding: los recibos de ejecucion verificables y la trazabilidad de memoria sirven como banco de pruebas para estudiar como detectar alucinaciones en modelos pequenos.
- Despliegue en PC con GPU de 12-16 GB: la variante podada de Qwen4-35B-A3B esta pensada para ejecutarse en ese rango de VRAM, cubriendo escritorios con RTX 3060/4060 Ti o equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los conjuntos de evaluacion y los registros de reproduccion se subiran progresivamente a medida que avancen los experimentos.

## Requisitos de hardware

- VRAM/RAM objetivo declarado: 16-32 GB de RAM en Mac y 12-16 GB de VRAM en PC con GPU.
- Variante para 16 GB de RAM: basada en Qwen3.5-9B.
- Variante para 32 GB de Mac y GPU de 16 GB: basada en una version podada de Qwen4-35B-A3B.
- No se especifican GPU concretas recomendadas (A100, H100, RTX 4090, etc.) ni estimaciones de VRAM por cuantizacion.
- Opciones de despliegue: no disponibles; la model card menciona futuras cuantizaciones GGUF, pero no detalla runtime (llama.cpp, Ollama, vLLM, TGI).
- Latencia y throughput: no disponibles.
- Mecanismo de gestion de memoria: descarga del modelo en reposo (idle unload) para liberar RAM y reactivacion bajo demanda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PiMini (yanauto) | No disponible (bases Qwen3.5-9B y Qwen4-35B-A3B) | No disponible | Sin benchmarks publicados | Apache-2.0 | Sin pesos subidos |
| Qwen3.5-9B | 9B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Modelo base propuesto |
| Qwen4-35B-A3B | 35B totales / 3B activos (segun nomenclatura) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Modelo base propuesto |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio esta en fase temprana de investigacion y arquitectura: no hay pesos, adaptadores ni GGUF publicados, por lo que no es desplegable hoy.
- No existen benchmarks ni evaluaciones publicadas que respalden las afirmaciones de rendimiento.
- Los modelos base propuestos son de terceros (Qwen); las condiciones de uso dependen tambien de las licencias de esos modelos, no solo de la Apache-2.0 del repositorio.
- Cobertura linguistica limitada a ingles y chino; no se declara soporte de castellano.
- El enfoque esta deliberadamente acotado a tareas diarias y uso de herramientas, no a programacion pesada ni chat abierto, lo que limita su aplicabilidad general.
- Riesgo de alucinacion mitigado por verificaciones en codigo, pero no eliminado; la fiabilidad depende de la calidad de esas comprobaciones.
- No se documentan sesgos conocidos ni politicas de seguridad mas alla del sandboxing y las aprobaciones del arnes.
- La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de descargas o valoraciones implican que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/yanauto/PiMini
- GitHub: https://github.com/yanauto/pimini
- Notas de arquitectura e investigacion previa: https://github.com/yanauto/pimini/blob/main/docs/01-pimini-deep-research.md
