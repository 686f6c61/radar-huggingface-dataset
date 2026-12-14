# venom2410/enzyme-knn

## Resumen

Enzyme-knn es un sistema de clasificación enzimática publicado en Hugging Face por el usuario venom2410 bajo el identificador `venom2410/enzyme-knn`. No se trata de un modelo de lenguaje generativo al uso, sino de un pipeline de inferencia que combina tres fuentes de evidencia para asignar números EC (Enzyme Commission) a secuencias proteicas: una búsqueda de alineamiento con DIAMOND contra las secuencias de entrenamiento, una búsqueda de vecinos más cercanos mediante TF-IDF sobre k-mers con hashing, y un clasificador ESM-2 de 8 millones de parámetros afinado para ello.

El sistema está etiquetado con los tags `leak-curber`, `enzyme` y `leaderboard`, lo que sugiere su participación en un entorno de evaluación tipo leaderboard con controles de fuga de datos (leak curbing). La model card describe un diseño orientado a garantizar que la inferencia siempre termine dentro de un límite de tiempo: cada etapa tiene un timeout y las evidencias ausentes se omiten en lugar de bloquear el pipeline.

El repositorio ocupa 1,3 GB, un tamaño coherente con el binario estático de DIAMOND, los índices de alineamiento y los artefactos del clasificador ESM-2. En el momento de redactar esta ficha el modelo no registra descargas ni likes, y no declara licencia, idiomas ni pipeline de Hugging Face. La información disponible sobre parámetros totales, contexto o datos de entrenamiento es muy limitada, por lo que numerosos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: alineamiento DIAMOND + kNN TF-IDF sobre k-mers + clasificador ESM-2 (transformer proteico) |
| Parametros totales | ESM-2 de 8M parámetros en el componente neuronal; el resto del pipeline no tiene parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el componente ESM-2 opera sobre secuencias proteicas; longitud máxima no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la entrada son secuencias proteicas, no texto natural) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repo incluye un binario estático de DIAMOND en `bin/` y artefactos de índice; el formato de los pesos del clasificador ESM-2 no se detalla) |

## Arquitectura y entrenamiento

El sistema no es un transformer monolítico sino un ensamblado de tres componentes con fusión de evidencias. El primero es una búsqueda de alineamiento con DIAMOND contra las secuencias únicas del conjunto de entrenamiento; las coincidencias votan por sus números EC con un peso exponencial `exp((bits - best_bits)/T)`, donde `bits` es la puntuación de alineamiento y `T` una temperatura. El segundo es una búsqueda de vecinos más cercanos sobre representaciones TF-IDF de k-mers con hashing. El tercero es un clasificador ESM-2 de 8M parámetros afinado, que se ejecuta únicamente en CPU y solo para consultas con alineamiento débil, hasta agotar un límite de tiempo.

Los pesos de fusión entre las tres fuentes se ajustan sobre un hold-out de las secuencias de entrenamiento. El diseño incorpora límites de tiempo por etapa y omite evidencias ausentes, de modo que la inferencia siempre finaliza. DIAMOND se distribuye como binario estático de Linux dentro de `bin/`, lo que simplifica el despliegue pero ata el pipeline a esa plataforma. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO; el clasificador ESM-2 sí implica un ajuste fino supervisado sobre etiquetas EC, pero los detalles no se documentan en la información disponible.

## Capacidades

- Clasificación de secuencias proteicas en números EC (Enzyme Commission) mediante fusión de tres fuentes de evidencia.
- Búsqueda de alineamiento local contra un conjunto de secuencias de referencia con DIAMOND.
- Recuperación de vecinos por similitud de k-mers mediante TF-IDF con hashing.
- Clasificación neuronal de respaldo con ESM-2 de 8M parámetros para consultas con alineamiento débil.
- Inferencia con garantía de finalización gracias a límites de tiempo por etapa y omisión de evidencias faltantes.
- Ejecución del componente neuronal en CPU, sin requerir GPU.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni generación de texto.

## Casos de uso

- Anotación funcional de proteínas en pipelines de metagenómica: el sistema asigna números EC a secuencias desconocidas combinando alineamiento y kNN, lo que resulta adecuado cuando se procesan miles de secuencias y se necesita una respuesta rápida con umbrales de confianza.
- Curado de bases de datos enzimáticas: las tres fuentes de evidencia permiten priorizar candidatos para revisión manual, usando la puntuación de fusión como indicador de consenso.
- Clasificación en entornos con restricciones de cómputo: al ejecutar el clasificador ESM-2 en CPU y limitar cada etapa en tiempo, el pipeline puede desplegarse en servidores sin GPU.
- Evaluación comparativa en leaderboards de clasificación enzimática: los tags `leaderboard` y `leak-curber` indican que el sistema está pensado para participar en evaluaciones controladas, donde su diseño de fusión y sus timeouts facilitan resultados reproducibles.
- Análisis de secuencias con alineamiento débil: el clasificador ESM-2 actúa como respaldo cuando DIAMOND y el kNN no aportan evidencia suficiente, cubriendo proteínas divergentes.
- Prototipado de herramientas de bioinformática: el binario estático de DIAMOND incluido en `bin/` simplifica el empaquetado en contenedores Linux para pruebas internas.
- Filtrado previo en estudios de enzimas industriales: la asignación EC rápida permite descartar candidatos antes de análisis experimentales costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica para el clasificador ESM-2 de 8M, que se ejecuta en CPU según la model card; no se especifica el consumo de memoria del resto del pipeline.
- GPU recomendadas: no se documentan; el diseño declara ejecución en CPU para el componente neuronal.
- Compatibilidad con GPU de consumo: no disponible; el pipeline parece orientado a CPU.
- Almacenamiento: el repositorio ocupa 1,3 GB, principalmente por el binario de DIAMOND y los índices de alineamiento y kNN.
- Opciones de despliegue: el binario estático de DIAMOND en `bin/` sugiere despliegue en Linux; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de pipeline.
- Latencia y throughput: no disponibles; la model card solo indica que cada etapa tiene un límite de tiempo y que la inferencia siempre finaliza.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| venom2410/enzyme-knn | Pipeline híbrido (alineamiento + kNN + ESM-2) | ESM-2 de 8M en el componente neuronal | No disponible | No disponible | Hugging Face |
| Herramientas de anotación EC basadas en alineamiento (p. ej. DIAMOND + reglas) | Alineamiento puro | No aplica | No aplica | Según herramienta | Amplia |
| Clasificadores ESM-2 afinados para EC | Transformer proteico | 8M–650M según variante | Longitud de secuencia proteica | Según variante | Hugging Face |

La comparativa es cualitativa porque no hay datos de rendimiento publicados para enzyme-knn. Frente a un alineamiento puro, el sistema añade kNN y un clasificador neuronal como respaldo, lo que puede mejorar la cobertura en secuencias divergentes a costa de mayor complejidad operativa. Frente a un clasificador ESM-2 puro, incorpora evidencia explícita de alineamiento, lo que puede aumentar la precisión cuando existen homólogos cercanos en el conjunto de referencia.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin autorización explícita y requiere contactar con el autor.
- No hay descargas ni likes registrados, lo que impide evaluar su adopción o validación por la comunidad.
- La model card no documenta sesgos, composición del dataset ni procedencia de las secuencias de entrenamiento, lo que dificulta auditar posibles sesgos taxonómicos.
- El riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de asignaciones EC erróneas cuando las tres fuentes de evidencia son débiles; el sistema no documenta umbrales de confianza ni calibración.
- El clasificador ESM-2 de 8M es el componente más pequeño de la familia ESM-2, lo que limita su capacidad representacional frente a variantes mayores.
- El pipeline depende de un binario estático de Linux para DIAMOND, lo que restringe la portabilidad a otras plataformas.
- Los límites de tiempo por etapa pueden provocar que se omitan evidencias en consultas lentas, degradando la calidad de la predicción sin aviso explícito.
- No se especifican idiomas ni dominios de aplicación más allá de la clasificación enzimática.
- La fecha de creación (2026) y la ausencia de pipeline declarado sugieren que el repositorio puede ser un artefacto de competición y no un modelo listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/venom2410/enzyme-knn
- Repositorio de DIAMOND: https://github.com/bbuchfink/diamond
