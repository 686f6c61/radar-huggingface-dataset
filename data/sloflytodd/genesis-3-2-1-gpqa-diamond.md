# SloflyTodd/genesis-3-2-1-gpqa-diamond

## Resumen

"genesis-3-2-1-gpqa-diamond" no es un modelo de lenguaje, sino un repositorio de resultados de evaluacion publicado en Hugging Face por el usuario SloflyTodd. Contiene el registro de una ejecucion "cold-blind" (a ciegas, sin acceso a web) del sistema denominado GENESIS 3.2.1 (B20) sobre el benchmark GPQA Diamond, formado por 198 preguntas de nivel doctoral en fisica, quimica y biologia.

El repositorio no incluye pesos, tokenizador ni configuracion de inferencia: solo documenta las metricas obtenidas (95,45% de acierto global, 189/198), hashes SHA-256 de compromiso para las predicciones y metadatos estructurados. La relevancia es metodologica: sirve como evidencia verificable de una evaluacion con politica anti-filtracion (canary) y coste declarado de 0 dolares en APIs externas.

Dado que no se publican arquitectura, parametros ni licencia, esta ficha describe el artefacto tal como existe y marca como "no disponible" toda especificacion del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene metadatos de evaluacion, no pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del sistema GENESIS 3.2.1 (B20): no se indica si es un transformer denso, un modelo MoE, un sistema hibrido ni si emplea tecnicas como decodificacion especulativa o atencion lineal. Tampoco consta el numero de parametros, el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

El unico elemento tecnico documentado es el protocolo de evaluacion: una ejecucion "cold-blind" sobre GPQA Diamond (198 preguntas, tarea `diamond` del dataset `Idavidrein/gpqa`) con prohibicion de acceso a la web, finalizada el 26 de diciembre de 2026 en 42,16 minutos, ejecutada segun el autor desde un portatil de 700 dolares y con 0,00 dolares de gasto en APIs externas. El repositorio publica tres hashes SHA-256 de compromiso (preguntas ciegas, predicciones sin web y predicciones finales) y omite deliberadamente las preguntas y las cadenas canary para respetar la politica anti-filtracion de GPQA.

## Capacidades

- Evaluacion de razonamiento cientifico de nivel doctoral en tres dominios: fisica (97,7%), quimica (96,8%) y biologia (78,9%).
- Ejecucion en modo "zero-web" (sin acceso a internet durante la primera pasada), lo que permite atribuir los aciertos a conocimiento interno y no a recuperacion.
- Registro reproducible mediante hashes SHA-256 y metadatos estructurados en `.eval_results/gpqa_diamond.yaml`.
- No se documentan capacidades de generacion de codigo, tool calling, agentes, vision, audio ni multilingues.
- No se documenta ningun modo de pensamiento ni etiquetas think en la model card.

## Casos de uso

- Auditoria de afirmaciones de rendimiento: un investigador puede cotejar los hashes SHA-256 publicados con su propia reproduccion del protocolo para verificar que las predicciones no se alteraron tras la ejecucion.
- Replicacion de evaluaciones anti-filtracion: el repositorio sirve de plantilla para documentar runs ciegos sobre benchmarks con politica canary, evitando la publicacion de preguntas.
- Analisis de desglose por dominio: las cifras por materia (fisica 84/86, quimica 90/93, biologia 15/19) permiten estudiar donde falla un sistema en tareas cientificas.
- Referencia en articulos y notas tecnicas: los datos de tiempo de ejecucion (42,16 min) y coste (0,00 USD) son citables para discutir evaluacion de bajo presupuesto.
- Control de regresiones entre versiones: al existir bundles relacionados de ejecuciones previas (Genesis 3.2, Dec 25 2026), se pueden comparar resultados entre iteraciones del sistema.
- Trazabilidad de artefactos de evaluacion en pipelines de MLOps: el formato YAML con hashes puede integrarse en un registro interno de evidencias de validacion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision global (cold-blind) | 95,45% (189/198) |
| Primera pasada sin web | 95,45% (189/198) |
| Fisica | 97,7% (84/86) |
| Quimica | 96,8% (90/93) |
| Biologia | 78,9% (15/19) |
| Tiempo total | 42,16 min |
| Gasto en APIs externas | 0,00 USD |

No se han publicado en la informacion disponible resultados comparativos con otros modelos, ni datos de MMLU, HumanEval o GSM8K. Las cifras anteriores proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente en esta ficha.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repositorio no contiene pesos ni indica el modelo subyacente.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el autor menciona una ejecucion desde un portatil de 700 dolares, pero sin especificar hardware ni si la inferencia fue local.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables al contenido del repositorio, que solo aloja metadatos y resultados.
- Latencia y throughput: no disponibles; el unico dato temporal es la duracion total del run (42,16 min para 198 preguntas).

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo con pesos publicados, por lo que no se puede comparar en parametros, contexto ni licencia con alternativas. Como referencia de categoria, GPQA Diamond se usa habitualmente para evaluar modelos como GPT-4, Claude o Gemini, pero en la informacion proporcionada no hay resultados de esos sistemas para contrastar.

## Limitaciones y advertencias

- El repositorio no contiene un modelo: no hay pesos, tokenizador, configuracion ni pipeline de inferencia; no es desplegable.
- Todas las metricas son autodeclaradas por el autor y no consta verificacion independiente; los hashes SHA-256 solo acreditan integridad del archivo, no que el resultado sea correcto.
- El rendimiento en biologia (78,9%) es notablemente inferior al de fisica y quimica, lo que sugiere cobertura desigual por dominio.
- No hay informacion sobre licencia, por lo que no puede asumirse ningun permiso de uso comercial del contenido.
- No se especifican sesgos, idiomas ni riesgos de alucinacion del sistema evaluado.
- El nombre "GENESIS 3.2.1 (B20)" no se corresponde con ningun modelo abiertamente conocido; no hay documentacion externa que respalde su existencia o sus caracteristicas.
- Debe respetarse la politica canary de GPQA: el propio repositorio evita publicar preguntas, y cualquier reutilizacion debe mantener esa restriccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SloflyTodd/genesis-3-2-1-gpqa-diamond
- Bundle de verificacion GPQA Diamond, Genesis 3.2.1 (B20): https://discoverybunker.com/keys-to-the-kingdom/b20/
- Bundle de verificacion GPQA Diamond, 25 de diciembre de 2026: https://discoverybunker.com/keys-to-the-kingdom/jaws/
- Teaser redactado SAIL AI-TX (run previo de Genesis 3.2): https://discoverybunker.com/keys-to-the-kingdom/sail-aitx-teaser/
- Hilo en X del autor: https://x.com/SloflyTodd/status/2137083454533574812
- Contacto: hillduck59+genesis@mail.grokbot.com
