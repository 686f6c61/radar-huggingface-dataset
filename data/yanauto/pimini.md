# yanauto/PiMini

## Resumen

PiMini es un proyecto de investigación en fase temprana (diciembre de 2026) que no constituye todavía un modelo con pesos publicados, sino un repositorio de diseño para un asistente local ligero orientado a ejecutarse de forma continua en equipos de consumo. Lo desarrolla el usuario independiente `yanauto` bajo licencia Apache-2.0 y se distribuye a través de Hugging Face y GitHub. El objetivo declarado es construir un agente local de 24/7 para Macs de 16-32 GB de RAM y PCs con GPU de 12-16 GB de VRAM, que gestione archivos cotidianos y rutinas locales sin enviar datos privados a la nube.

El enfoque técnico se aleja de los modelos grandes de propósito general: apuesta por modelos pequeños ajustados a tareas concretas (partiendo de builds pequeños de Qwen4) y por un arnés de agente (`pi`-style harness) con sobrecarga mínima en el primer turno, descarga del modelo en reposo para liberar RAM y puertas de aprobación estrictas antes de ejecutar acciones peligrosas. La propuesta central es que un modelo pequeño no debe confiarse para no alucinar, sino que sus acciones se validan en código mediante comprobaciones de grounding sobre los recibos de ejecución de herramientas y citas exactas contra archivos locales.

La relevancia actual del proyecto radica en su tesis sobre el coste de arranque de los frameworks de agentes: según el autor, la mayoría consumen entre 10.000 y 14.000 tokens solo para inicializarse, lo que penaliza a modelos pequeños con ventanas de contexto limitadas. PiMini propone reducir drásticamente ese overhead y priorizar la privacidad y la verificabilidad sobre la capacidad bruta. No hay parámetros, contexto ni benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (se mencionan builds pequeños de Qwen4 como base) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se anuncia la publicación progresiva de pesos cuantizados y GGUFs) |
| Idiomas soportados | inglés, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (no hay pesos ni GGUFs subidos todavía) |

## Arquitectura y entrenamiento

La información disponible no describe una arquitectura de red concreta. El proyecto se presenta como un sistema compuesto por tres piezas: un arnés de agente minimalista con bajo overhead en el primer turno, descarga del modelo en reposo y sandboxing del sistema operativo con puertas de aprobación duras; un conjunto de comprobaciones de grounding aplicadas en código (verificación de recibos de ejecución de herramientas, cotejo de citas exactas contra archivos locales y trazabilidad del origen de las entradas de memoria); y modelos locales pequeños ajustados específicamente para tareas diarias acotadas, en lugar de para programación pesada o chat abierto.

El autor indica que parte de builds pequeños de Qwen4, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones de inferencia como decodificación especulativa o atención lineal. Los adaptadores, pesos cuantizados, conjuntos de evaluación y registros de reproducción se irán publicando a medida que avancen los experimentos.

## Capacidades

- Gestión de archivos y rutinas locales cotidianas en la propia máquina del usuario, sin envío de datos a la nube.
- Ejecución de herramientas con verificación en código de los recibos de ejecución (tool use con grounding comprobado).
- Comprobación de citas exactas contra archivos locales para reducir afirmaciones no sustentadas.
- Memoria persistente con trazabilidad del origen de cada entrada almacenada.
- Descarga del modelo en reposo para liberar RAM y mantener el equipo silencioso, con reactivación bajo demanda.
- Sandboxing a nivel de sistema operativo y puertas de aprobación obligatorias antes de acciones consideradas de riesgo.
- Soporte de inglés y chino.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo de razonamiento extendido.

## Casos de uso

- Asistente personal permanente en un Mac de 16-32 GB: el modelo permanece disponible para consultas y tareas de archivos durante toda la jornada, con descarga en reposo para no consumir RAM de forma continua.
- Organización y búsqueda de documentación local: indexación y consulta de archivos del usuario con citas exactas verificadas contra el contenido real, lo que permite confiar en las referencias devueltas.
- Automatización de rutinas del sistema con aprobación humana: el arnés exige confirmación explícita antes de ejecutar operaciones destructivas, adecuado para scripts de limpieza o reorganización de directorios.
- Despliegue en PC con GPU de 12-16 GB para equipos de desarrollo que necesitan un agente de bajo consumo sin depender de APIs externas.
- Escenarios con requisitos de privacidad: al ejecutarse íntegramente en local, resulta apto para entornos donde los datos no pueden salir de la máquina, como notas personales o documentos internos.
- Investigación sobre agentes pequeños: el repositorio publica notas de arquitectura, comparativas de overhead del arnés y callejones sin salida, lo que lo hace útil como base para experimentación en verificación de grounding y seguridad de memoria.
- Prototipado de asistentes acotados por dominio: al ajustarse a tareas diarias concretas en lugar de chat abierto, encaja en flujos donde la latencia y el coste por consulta importan más que la amplitud de conocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible al no existir pesos publicados.
- Hardware objetivo declarado por el autor: Macs con 16-32 GB de memoria unificada y PCs con GPU de 12-16 GB de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el proyecto está diseñado explícitamente para GPUs de consumo de 12-16 GB, pero no se especifican modelos concretos.
- Opciones de despliegue: se anuncia la publicación progresiva de GGUFs, lo que apunta a llama.cpp u Ollama como vías previstas; no se confirman vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han publicado parámetros, contexto ni resultados de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos, GGUFs ni adaptadores: no es utilizable para inferencia en el estado actual.
- Proyecto en fase temprana de investigación y arquitectura, mantenido por un autor individual; la madurez y el soporte a largo plazo no están garantizados.
- Solo se declaran inglés y chino; no hay soporte documentado de castellano.
- Al tratarse de modelos pequeños ajustados a tareas acotadas, cabe esperar un conocimiento general limitado y mayor propensión a errores fuera de su dominio, motivo por el que el diseño recurre a verificación en código.
- El propio autor reconoce el riesgo de alucinación como problema central que el arnés intenta mitigar, no eliminar.
- La licencia Apache-2.0 permite uso comercial, pero al no existir artefactos publicados no puede evaluarse el cumplimiento de las licencias de los modelos base de Qwen4 empleados.
- No hay datos sobre sesgos, evaluación de seguridad ni resultados reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/yanauto/PiMini
- GitHub: https://github.com/yanauto/pimini
- Notas de arquitectura y estado del arte: https://github.com/yanauto/pimini/blob/main/docs/01-pimini-deep-research.md
