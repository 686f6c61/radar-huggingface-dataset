# rxavier/spica-ranker

## Resumen

Spica ranker es un modelo de ranking para recomendación musical secuencial, desarrollado por el usuario rxavier y publicado en Hugging Face bajo licencia MIT. No es un modelo generativo: dado un contexto de hasta seis pistas recientes, puntúa cada pista candidata y devuelve la de mayor puntuación como continuación más probable. Resuelve el problema de la predicción de la siguiente pista (next-track prediction) en escenarios de radio, listas de reproducción y sesiones de DJ.

El modelo es deliberadamente compacto: 1.684.785 parámetros totales, con un checkpoint de 0,1 GB. Está entrenado sobre 7.454.667 transiciones observadas procedentes de ocho fuentes (emisoras de radio, listas de reproducción y programas de DJ). Su relevancia radica en que demuestra que un ranker minúsculo, alimentado únicamente con descriptores acústicos de bajo nivel de Essentia y el año de publicación, puede superar ampliamente a alternativas basadas en similitud coseno.

La arquitectura combina un codificador compartido de pistas (377 descriptores + año → vector de 256 dimensiones), un transformer de dos capas sobre el contexto reciente y una cabeza de cross-attention que puntúa candidatos. Incluye un runner en numpy que replica el forward pass sin torch ni onnxruntime, con paridad numérica de aproximadamente 3e-6 de error absoluto máximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 2 capas sobre contexto + cross-attention + MLP de scoring; codificador compartido de pistas |
| Parametros totales | 1.684.785 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 6 pistas recientes |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo no linguistico; entrada acustica) |
| Licencia | MIT |
| Formato de pesos | safetensors (tambien ejecutable en numpy puro) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas. Primero, cada pista se codifica de forma independiente y sin contexto mediante un codificador compartido que transforma 377 descriptores numéricos de bajo nivel de Essentia más el año de publicación en un vector de 256 dimensiones. El año se codifica como `[z, known]`, de modo que el valor 0 representa año desconocido. Después, la secuencia de hasta seis pistas recientes se procesa con embeddings posicionales y un transformer de dos capas, cuyo resumen se obtiene por media (mean summary). Finalmente, cada candidato pasa por cross-attention sobre los tokens de contexto y se puntúa con un MLP que combina `[candidate, summary, candidate * summary]`.

Un detalle técnico relevante es que las 71 probabilidades de clasificadores de alto nivel de Essentia no forman parte de la entrada: eliminarlas cuesta solo un 1,4 % relativo de R@1 en validación (0,0812 frente a 0,0823 sobre filas idénticas), lo que se considera ruido, y permite prescindir de la etapa Gaia/SVM del analizador. El entrenamiento usó 7.454.667 transiciones de ocho fuentes, con negativos muestreados y sin ramas opcionales en el checkpoint. El autor documenta experimentos de ablación: eliminar el año cuesta un 33 %, eliminar los descriptores de bajo nivel un 25 %, y añadir negativos del mismo artista destruye el top-1 de repetición de artista (del 59 % al 5 %) a cambio de perder un 30 % de precisión entre artistas distintos.

## Capacidades

- Ranking de pistas candidatas: devuelve una puntuación por candidato; la mayor puntuación es la elección.
- Predicción de la siguiente pista a partir de un contexto de hasta seis pistas.
- Codificación sin contexto del catálogo completo: la proyección 256×256 y un matmul permiten puntuar toda una biblioteca por consulta.
- Ejecución en numpy puro (`numpy_runner.py`) sin dependencia de torch ni onnxruntime, con paridad de ~3e-6 frente al módulo torch.
- Manejo de año desconocido mediante la codificación `[z, known]`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo generativo.
- No incorpora visión, audio ni modo thinking.

## Casos de uso

- Radio automatizada: dado el historial reciente de la emisora, el modelo puntúa el catálogo de candidatas y selecciona la siguiente emisión; su entrenamiento con fuentes de radio (KEXP, BBC, NTS) lo hace adecuado para este flujo.
- Generación de listas de reproducción continuas: encadenar la puntuación sobre una biblioteca previamente codificada permite construir secuencias coherentes sin reencoding por consulta.
- Selección de siguiente tema en sesiones de DJ: el contexto de seis pistas captura la progresión reciente y el ranker propone continuaciones acordes.
- Filtrado previo en sistemas de recomendación: usar la puntuación como señal de ranking dentro de un pipeline mayor, combinándola con filtros de negocio.
- Servicio ligero en producción: gracias al runner numpy y a los 1,68 M de parámetros, puede desplegarse en workers de análisis sin cargar torch.
- Investigación y evaluación de modelos de recomendación musical: sirve como baseline fuerte frente a similitud coseno sobre características de Essentia.
- Cold-start controlado: el modelo mantiene un R@1 de 0,0726 en filas sin historial de reproducción del ancla, útil cuando el usuario es nuevo.

## Benchmarks y rendimiento

Evaluación pooled con 256 candidatos sobre un conjunto de validación separado por fuente (169.670 filas); el azar es 1/256 = 0,0039.

| Metodo | R@1 |
|---|---:|
| Aleatorio | 0,0039 |
| Coseno Essentia al contexto | ~0,01 |
| **Spica ranker** | **0,0812** |
| Media macro por fuentes | 0,0660 |

Por fuente (filas de validación): kexp 0,1004; nts 0,1153; bbc1 0,0878; deezer 0,0768; wxyc 0,0480; abc 0,0393; bbc6 0,0333; bbc2 0,0275. Por longitud de contexto: una pista 0,0667; dos 0,0887; tres o más 0,1165. Filas cold-start 0,0726; warm 0,0818; track-disjoint 0,1288.

Frente al catálogo completo (403.219 grabaciones, 2.000 filas): hit@1k del 13,9 %, rango mediano 24.571 y p_better 0,836. El mismo modelo alcanza 0,1482 con 256 candidatos y 0,3488 con 32. Contra todas las continuaciones observadas por ancla: hit@1 2,75 %, hit@10 8,90 %, hit@32 14,9 %, hit@100 24,8 %.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 0,1 GB y el modelo tiene 1,68 M de parámetros.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: módulo PyTorch (`SpicaRanker.from_pretrained`), runner numpy puro (`numpy_runner.py`) y carga directa de `model.safetensors` y `config.json`.
- Latencia y throughput: no disponibles de forma explícita; el diseño permite codificar el catálogo una sola vez y reejecutar solo la cabeza por consulta (una proyección 256×256 y un matmul sobre el catálogo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spica ranker | 1,68 M | 6 pistas | Ranker con transformer + cross-attention | MIT | Hugging Face |
| Coseno Essentia (baseline) | 0 | 6 pistas | Similitud coseno sobre descriptores | no aplica | Implementacion propia |
| Coseno sobre 71 dims de alto nivel | 0 | 6 pistas | Similitud coseno | no aplica | Implementacion propia |

No se dispone de datos de otros rankers neuronales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Repetición de artista: en todo el catálogo, el 59 % de las primeras elecciones son de un artista ya presente en el contexto, frente al 7 % en los datos; los filtros de producción deben aplicarse antes del ranking.
- Las métricas de coincidencia exacta subestiman el rendimiento, ya que la siguiente pista no está determinada de forma única.
- Procedencia de las características: entrenado con descriptores de bajo nivel de AcousticBrainz tal como se publicaron (envíos colaborativos de audio arbitrario); calcular los mismos descriptores localmente con el mismo binario de Essentia reproduce valores cercanos, pero la codificación de audio es la principal fuente de varianza.
- El modelo solo ordena; no tiene noción del gusto del oyente más allá del contexto suministrado.
- Sin soporte multilingüe ni de texto: la entrada es exclusivamente acústica y numérica.
- Licencia MIT: permite uso comercial, pero no se documentan garantías ni restricciones adicionales.
- Los rangos en el catálogo completo son grandes (mediana 24.571), por lo que el hit@1k del 13,9 % debe interpretarse en el contexto de un catálogo de 403.219 grabaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rxavier/spica-ranker
- Model card original: https://huggingface.co/rxavier/spica-ranker (README del repositorio)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
