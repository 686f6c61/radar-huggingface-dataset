# OSMIA/OSM-IA-Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive

## Resumen

OSM-IA-Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive es una cuantizacion GGUF multimodal (image-text-to-text) del modelo Qwen/Qwen3.6-35B-A3B, redistribuida por el usuario OSMIA a partir del trabajo original de HauhauCS. Se trata de una variante "uncensored" (abliterated) que elimina los rechazos del modelo base manteniendo, segun el autor, el 100 % de las capacidades originales sin cambios en datasets ni arquitectura.

El modelo emplea una arquitectura Mixture of Experts (MoE) con 35B parametros totales y aproximadamente 3B activos por token, 256 expertos con 8 enrutados por token, y una arquitectura hibrida que combina atencion lineal con atencion softmax completa en proporcion 3:1 sobre 40 capas. Ofrece 262K tokens de contexto nativo y capacidades multimodales nativas (texto, imagen y video).

Su relevancia radica en que ofrece un modelo MoE de gran contexto con vision, empaquetado en cuantizaciones GGUF optimizadas (perfiles K_P e imatrix) ejecutables en llama.cpp, LM Studio y runtimes compatibles, con la particularidad de estar desbloqueado frente a rechazos. El repositorio ocupa 247,4 GB y acumula 2.998 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (atencion lineal + softmax completa, ratio 3:1), 40 capas, 256 expertos con 8 enrutados por token |
| Parametros totales | 35B (34.660.610.688 segun metadatos del Hub) |
| Parametros activos | ~3B por pasada forward |
| Longitud de contexto | 262K tokens nativos (se recomienda mantener al menos 128K para preservar el modo thinking) |
| Tipos de cuantizacion | GGUF: Q8_K_P, Q8_0, Q6_K_P, Q6_K, Q5_K_P, Q5_K_M, Q4_K_P, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_P, Q3_K_M, IQ3_M, Q2_K_P, IQ2_M; proyector multimodal mmproj f16 |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones con importance matrix) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B usa una arquitectura MoE hibrida: de las 40 capas, tres cuartas partes emplean atencion lineal y una cuarta parte atencion softmax completa, lo que reduce el coste computacional en contextos largos manteniendo capacidad de recuperacion precisa. El enrutado activa 8 de los 256 expertos por token, resultando en unos 3B parametros activos sobre 35B totales.

Esta version concreta es una redistribucion del modelo abliterated de HauhauCS, que aplica tecnicas de abliteration para eliminar los mecanismos de rechazo sin reentrenar sobre nuevos datasets. Las cuantizaciones se generan con importance matrix (imatrix) para preservar calidad en los pesos modificados, e incluyen los perfiles K_P ("Perfect") propietarios de HauhauCS, que segun el autor mejoran la calidad en 1-2 niveles de cuantizacion con solo un 5-15 % de aumento de tamano. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think) y modo no-thinking, con ajustes de muestreo recomendados distintos para cada uno.
- Procesamiento multimodal nativo: texto, imagen y video (pipeline image-text-to-text), con proyector mmproj independiente en GGUF.
- Razonamiento multi-paso y tareas de codigo y matematicas (capacidades heredadas del modelo base Qwen3.6).
- Conversacion multi-turno con ventana de 262K tokens.
- Capacidades multilingues (ingles, chino y otros idiomas).
- Comportamiento "uncensored": el autor reporta 0/465 rechazos en su evaluacion de la variante Aggressive.
- Compatibilidad con endpoints y runtimes GGUF (llama.cpp con flag `--jinja`, LM Studio).

## Casos de uso

- Atencion al cliente automatizada: con 262K tokens de contexto, el modelo puede mantener conversaciones multi-turno extensas con historial completo y documentacion adjunta sin truncar.
- Analisis de documentos con imagenes: el soporte multimodal permite extraer y razonar sobre informacion de capturas, diagramas o documentos escaneados en un mismo pipeline image-text-to-text.
- Generacion de codigo en produccion: las capacidades de codigo del modelo base y el modo thinking permiten integrarlo en pipelines de CI/CD para revision, generacion de tests o explicacion de cambios.
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated con 0/465 rechazos, sirve para estudiar el comportamiento de modelos sin guardrails de rechazo en entornos controlados.
- Procesamiento de video y analisis visual: la capacidad multimodal nativa de video permite resumir o etiquetar contenido audiovisual en flujos de moderacion o catalogacion.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (21 GB) e IQ4_XS (19 GB) permiten ejecutar un MoE de 35B en GPUs de 24 GB de VRAM con llama.cpp o LM Studio.
- Asistentes de razonamiento con contexto largo: el modo thinking con 128K+ de contexto es adecuado para tareas de analisis de repositorios completos o corpus extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion proporcionado por el autor es la cifra de 0/465 rechazos en la variante Aggressive.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de archivo GGUF): Q8_K_P 44 GB, Q6_K_P 31 GB, Q5_K_P 28 GB, Q4_K_P 23 GB, Q4_K_M 21 GB, IQ4_NL 20 GB, IQ4_XS 19 GB, Q3_K_P 19 GB, IQ3_M 15 GB, Q2_K_P 15 GB, IQ2_M 11 GB. A esto hay que sumar el proyector mmproj f16 (899 MB) y el overhead de contexto KV, especialmente con ventanas de 128K-262K.
- GPU recomendadas: para cuantizaciones Q8/Q6, GPUs de 48-80 GB (A100 80GB, H100, A6000); para Q4/IQ4, GPUs de 24 GB (RTX 4090, RTX 3090) con margen ajustado; para Q2/IQ2, GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con cuantizaciones Q4 o inferiores, y en GPUs de 12-16 GB con cuantizaciones IQ2/Q2.
- Opciones de despliegue: llama.cpp (con flag `--jinja` para el chat template correcto), LM Studio, y cualquier runtime compatible con GGUF. Los quants K_P son compatibles sin builds especiales.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~3B activos, el coste por token es inferior al de un denso de 35B, pero no se proporcionan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-IA-Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B totales / ~3B activos (MoE) | 262K | Si (texto, imagen, video) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B totales / ~3B activos (MoE) | 262K | Si | Apache-2.0 | Pesos originales en Hugging Face |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive (origen) | 35B totales / ~3B activos (MoE) | 262K | Si | Apache-2.0 | GGUF en Hugging Face |

La diferencia principal frente al modelo base es la eliminacion de rechazos mediante abliteration; frente al repositorio original de HauhauCS, esta ficha es una redistribucion (re-upload) con los mismos artefactos. No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre variantes.

## Limitaciones y advertencias

- Al ser una variante uncensored, el modelo no aplica rechazos de seguridad: puede generar contenido danino, ilegal o sensible sin filtros, lo que exige controles externos en produccion.
- El autor advierte de que la variante Aggressive puede anadir breves disclaimers heredados del entrenamiento del modelo base, aunque el contenido completo siempre se genera.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible.
- La abliteration puede degradar ligeramente capacidades en tareas sensibles a la alineacion; el autor afirma que no, pero no aporta evaluaciones comparativas.
- El contexto nativo es de 262K, pero el autor recomienda mantener al menos 128K para preservar el modo thinking; ventanas menores pueden afectar al razonamiento.
- Los quants K_P pueden mostrarse como "?" en la columna de cuantizacion de LM Studio (problema de visualizacion, no de carga) y el widget de compatibilidad de hardware de Hugging Face no los reconoce.
- El repositorio ocupa 247,4 GB, lo que implica descargas muy pesadas si se quieren varias cuantizaciones.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Repositorio original de HauhauCS: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Discord del autor: https://discord.gg/hKrYsatX9X
- Los resultados de busqueda web sobre "OSMIA" corresponden a entidades no relacionadas (polinizacion, jabones, revista de himenopteros) y no son relevantes para este modelo.
