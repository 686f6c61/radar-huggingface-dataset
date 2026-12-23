# speediedan/looped-lens-20261211-residavg29

## Resumen

`speediedan/looped-lens-20261211-residavg29` es un paquete de artefactos de interpretabilidad publicado por el usuario speediedan, no un modelo de lenguaje entrenado de uso general. Contiene el corte correspondiente a la "visita 29" de los mapas `residavg_U` de un experimento de lentes en bucle (looped lens), empaquetado para su perfilado en NDIF dentro del proyecto interpretune/looped-lens-dynamics (issue #198, P2-Q73b). El repositorio ocupa 0,1 GB e incluye los tensores `A.29`/`b.29` (mapa ident_U de la visita 29) y `g.29`/`c.29` junto con los pesos compartidos down/up del checkpoint promediado de la variante residavg.

El interés del artefacto es metodológico: completa los mapas publicados en el repositorio `speediedan/looped-lens-20261210T1354` (que solo incluía las visitas 0, 2, 9, 17, 32, 37, 39, 44, 45 y 46) y permite analizar la dinámica por visita de una representación congelada `ident_U` más una ruta FiLM promediada sobre `[rmsn(h); rmsn(finished blocks)]`. El paquete se acompaña de 88.552 filas de texto de entrenamiento procedentes de 31 familias de tareas, con etiquetas derivadas de fuentes públicas o del propio modelo en el caso de trivia abierta.

No hay información sobre arquitectura del modelo subyacente, número de parámetros ni ventana de contexto, por lo que esta ficha se limita a documentar lo que el autor declara y marca el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefacto de interpretabilidad: mapas `residavg_U` con ruta FiLM promediada sobre `[rmsn(h); rmsn(finished blocks)]`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (tensores `A.29`, `b.29`, `g.29`, `c.29` y pesos down/up compartidos) |
| Tamano del repositorio | 0,1 GB |
| Filas de datos de entrenamiento | 88.552 (31 familias de tareas) |
| Pipeline | No disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto no documenta una arquitectura de red neuronal completa, sino componentes de un mecanismo de lentes en bucle: mapas `ident_U` congelados por visita (aquí la visita 29, correspondiente a `A.29`/`b.29` del experimento #125) y una ruta FiLM con pesos promediados entre checkpoints (`g.29`/`c.29` y pesos down/up compartidos del checkpoint promediado de #139). La ruta FiLM opera sobre una concatenación de `rmsn(h)` y `rmsn(finished blocks)`, lo que sugiere un esquema de normalización RMS seguido de modulación afín condicionada por el estado de bloques ya procesados.

Los datos asociados a los ajustes (#137) comprenden 88.552 filas de texto de 31 familias. La composición declarada por el autor es: 38.206 filas de generadores propios bajo CC0 1.0 (aritmética, comparaciones, pasos de calendario, seguimiento, listas y similares, de las cuales 3.769 son de "palabra en mente" y 656 insertan ítems en frases de WikiText-103); 9.388 filas adaptadas de TwoHopFact (CC BY 4.0); 8.648 de relaciones LRE (MIT); 4.063 de Calc-MathQA sobre MathQA (Apache 2.0); 3.831 de GSM8K (MIT); 4.074 de listas de errores ortográficos comunes de Wikipedia dentro de WikiText-103 (CC BY-SA 4.0 y CC BY-SA 3.0); 3.588 de NorthEuraLex (CC BY 4.0); 622 de etiquetas de Wikidata (CC0 1.0); 3.303 de Concepticon (CC BY 4.0, 1.987 dentro de WikiText-103); 2.224 de MuSiQue (CC BY 4.0); 1.892 de MQuAKE (MIT); 1.465 de Hopping Too Late (MIT); 2.121 de TriviaQA (Apache 2.0); 2.027 de Natural Questions open (CC BY-SA 3.0); y 1.574 de ProPara (Apache 2.0). El autor indica que ninguna pregunta de desafío se usó para entrenamiento.

## Capacidades

- El paquete no es un modelo generativo desplegable: no se documentan capacidades de generación de texto, razonamiento, código o matemáticas del artefacto en sí.
- Su función es servir de material de perfilado por visita en NDIF para el análisis de dinámica de lentes en bucle (issue #198, P2-Q73b).
- Incluye los mapas `ident_U` de la visita 29 y los parámetros FiLM promediados, lo que permite reproducir o inspeccionar el comportamiento de esa visita concreta.
- Acompaña un conjunto de 88.552 filas de texto de 31 familias de tareas, con etiquetas calculadas o nombradas por la fuente, salvo las filas de trivia abierta, cuya etiqueta es la primera palabra de respuesta del propio modelo.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento ni capacidades multimodales.
- Capacidades multilingües: no disponibles; la única señal es la presencia de NorthEuraLex y etiquetas de Wikidata en los datos, sin especificación de idiomas del modelo.

## Casos de uso

- Perfilado de dinámica de lentes en bucle: cargar los tensores `A.29`/`b.29` y `g.29`/`c.29` en NDIF para medir la activación en la visita 29 y compararla con las visitas ya publicadas (0, 2, 9, 17, 32, 37, 39, 44, 45, 46), lo que permite trazar la evolución de la representación a lo largo de las visitas.
- Auditoría de reproducibilidad: verificar que los mapas de la visita 29 coinciden con los ajustes originales de #125 y #139, comprobando que `A.29`/`b.29` provienen del mapa `ident_U` y que `g.29`/`c.29` y los pesos down/up corresponden al checkpoint promediado.
- Estudio de la ruta FiLM: analizar cómo la modulación condicionada por `[rmsn(h); rmsn(finished blocks)]` afecta a la representación en la visita 29 frente a visitas tempranas y tardías.
- Evaluación de sesgos de etiquetado: usar las 88.552 filas con sus etiquetas por fuente para estudiar cómo influye el origen de la etiqueta (calculada, nombrada o autoetiquetada en trivia) en los resultados del análisis.
- Investigación sobre tareas de razonamiento de múltiples saltos: emplear las filas de TwoHopFact, MuSiQue, MQuAKE y Hopping Too Late para estudiar el comportamiento de la lente en tareas de encadenamiento de hechos.
- Análisis de robustez ortográfica y léxica: utilizar las 4.074 filas de errores ortográficos comunes y las 3.303 de Concepticon para examinar la sensibilidad de la representación a variaciones léxicas.
- Docencia y divulgación en interpretabilidad: el paquete, de 0,1 GB, es lo bastante pequeño para distribuirse en talleres y reproducir ejercicios de perfilado por visita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que los tensores caben con holgura en cualquier GPU consumer, pero no se especifica el modelo subyacente necesario para ejecutar el perfilado.
- GPU recomendadas: no disponibles. El perfilado declarado se realiza en NDIF (infraestructura remota), no en hardware local.
- Cabe en GPU consumer: el artefacto en sí (0,1 GB) sí; el modelo sobre el que se aplican los mapas no está documentado.
- Opciones de despliegue: no disponibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El flujo previsto es la carga de tensores para perfilado en NDIF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen artefactos comparables documentados en la información proporcionada; el único repositorio relacionado citado es la publicación previa del mismo autor (`speediedan/looped-lens-20261210T1354`), que contiene las visitas 0, 2, 9, 17, 32, 37, 39, 44, 45 y 46, frente a la visita 29 que añade este paquete.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe tratarse como tal ni esperar de él generación de texto, razonamiento o código.
- La licencia no está declarada en la información disponible; antes de reutilizar los tensores o los datos conviene consultar al autor, especialmente porque los datos agregados incluyen fuentes con licencias distintas (CC0, CC BY 4.0, CC BY-SA 3.0/4.0, MIT, Apache 2.0).
- Los datos de entrenamiento mezclan etiquetas calculadas, nombradas por la fuente y autoetiquetadas por el modelo (trivia abierta), lo que puede introducir sesgo en el análisis si no se estratifica por origen.
- El artefacto está empaquetado para un propósito muy específico (perfilado en NDIF, issue #198, P2-Q73b); su uso fuera de ese contexto no está documentado.
- No hay información sobre idiomas, sesgos, riesgo de alucinación ni comportamiento en producción del modelo subyacente.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay validación externa conocida.
- Las referencias a los issues #125, #137, #139 y #198 son internas del proyecto del autor y no se enlazan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-residavg29
- Repositorio previo del autor: https://huggingface.co/speediedan/looped-lens-20261210T1354
- TwoHopFact (Yang, Gribovskaya, Kassner, Geva y Riedel, ACL 2024): https://arxiv.org/abs/2402.16837
- GSM8K (Cobbe et al.): https://arxiv.org/abs/2110.14168
- Hopping Too Late (Biran et al., EMNLP 2024): https://arxiv.org/abs/2406.12775
- Proyecto interpretune/looped-lens-dynamics (issue #198, P2-Q73b): no disponible como URL en la información proporcionada
