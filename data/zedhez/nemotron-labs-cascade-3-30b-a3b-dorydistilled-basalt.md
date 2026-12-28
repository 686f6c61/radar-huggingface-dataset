# ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-Basalt

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-Basalt es una destilación del modelo mixto de expertos Cascade-3-30B-A3B de NVIDIA Labs realizada por ZedHez, que incorpora el razonamiento iterativo refinado en bucle del modelo Dory2.0-4B de NVIDIA (4 iteraciones) dentro de los pesos densos nativos de Cascade-3, con el objetivo de obtener capacidades de razonamiento matemático de nivel olimpiada sin el coste computacional del bucle iterativo y sin modificar el motor de inferencia.

El modelo usa una arquitectura híbrida Mamba-2 + transformer con mezcla de expertos (30.000 millones de parámetros totales, 3.000 millones activos) y se distribuye en packs empaquetados en formato propietario Basalt (BASALTMF v3) que combinan cuantización NVFP4 en los expertos enrutados y MXFP8 o NVFP4 en las capas densas, junto con un borrador de decodificación especulativa DFlash 2 incluido en el mismo archivo. Los resultados publicados por el autor muestran una mejora de 15,70 puntos en matemáticas de olimpiada (de 44,72 % a 60,42 % en pass@1) y la eliminación total de truncamientos por sobrepensamiento (de 26,9 % a 0,0 %).

Su relevancia actual radica en dos aspectos: demuestra que es posible destilar el comportamiento de un modelo iterativo de razonamiento en un modelo no iterativo, y ofrece un paquete listo para producción en GPUs Blackwell de consumo (RTX 5090) con decodificación especulativa integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H híbrida (Mamba-2 + transformer) con mezcla de expertos y decodificación especulativa DFlash 2 incluida |
| Parametros totales | 30B (según el identificador 30B-A3B) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; capas densas en MXFP8 o NVFP4_PLANES; GGUF Q4_K_M (con capas de respaldo Q5_0/Q8_0); BF16 de referencia para la receta de calibración |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (OpenMDW 1.1, licencia personalizada de NVIDIA) |
| Formato de pesos | `.basalt` (BASALTMF v3), GGUF; safetensors no disponible en este repo |

## Arquitectura y entrenamiento

La arquitectura es Nemotron H, una red híbrida que combina capas Mamba-2 (modelo de espacio de estados) con capas de atención transformer y una mezcla de expertos con 30B parámetros totales y 3B activos. El pack incluye además el borrador DFlash 2 para decodificación especulativa, que acelera la generación sin pérdida de precisión (desviación de logprob de 0,000 frente a la inferencia sin especulación según el autor).

El entrenamiento es una destilación del modelo Dory2.0-4B de NVIDIA, que ejecuta 4 bucles de refinamiento sobre el propio razonamiento, hacia los pesos densos de Cascade-3-30B-A3B. La destilación se realizó sobre problemas matemáticos de competición verificados (Olimpiada y nivel universitario) estrictamente reservados para evaluación. No hay constancia en la información disponible de números de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento matemático de nivel olimpiada y universitario, incluida la resolución de problemas con lógica extendida.
- Modo de razonamiento con cadena de pensamiento (etiquetas think) sin truncamientos por sobrepensamiento (0,0 % en el conjunto de olimpiada del autor).
- Generación de código con ejecución verificada en sandbox (HumanEval y MBPP).
- Soporte de decodificación especulativa integrada mediante DFlash 2, con el borrador incluido en el propio pack Basalt.
- Capacidades orientadas a código agéntico según las etiquetas del repositorio (`agentic-coding`).
- Multi-try y muestreo consistente: el autor evalúa el modelo con múltiples candidatos (`n=4` a `n=6`) y voto por mayoría.
- Idiomas adicionales al inglés: no disponible.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está optimizado para problemas de Olimpiada y MATH/AoPS con 97,00 % en pass@1 en el conjunto estándar de 100 problemas del autor, con truncamiento nulo, por lo que es apto para pipelines de evaluación matemática automatizada.
- Asistencia en educación matemática formal: la destilación de un modelo iterativo permite obtener explicaciones con varios pasos sin el coste de 4 pasos completos de inferencia, útil en tutoría interactiva con latencia reducida.
- Generación de código en producción: con puntuaciones registradas de 70-82 % en HumanEval y 73-75 % en MBPP según formato, puede integrarse en pipelines de generación de código con verificación en sandbox.
- Flujos de codificación agéntica: la etiqueta `agentic-coding` y la arquitectura MoE activa de 3B parámetros permiten ejecutar agentes de código en GPUs de consumo con coste por token reducido.
- Inferencia en GPUs Blackwell de consumo: al ocupar 17,84-18,43 GiB en formato Basalt, es desplegable en una única RTX 5090, lo que permite experimentación local con matemáticas y código.
- Decodificación especulativa de bajo coste: el DFlash 2 embebido permite servir el modelo con aceleración de decodificación sin desplegar un borrador separado, útil en endpoints de producción con presupuesto de VRAM ajustado.
- Evaluación de técnicas de destilación: como artefacto de investigación, permite comparar comportamiento iterativo frente a no iterativo en el mismo conjunto de problemas verificados.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluación con `\boxed{}` y conjuntos estrictamente reservados):

**Matemáticas de Olimpiada/Universidad (60 problemas)**

| Sistema | pass@1 | mayoría@N | pass@N | Truncamiento | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Original Cascade-3 Basalt (n=6, t=0,7) | 44,72 % | 61,67 % (maj@6) | 71,67 % (pass@6) | 26,9 % | 6.949 |
| DoryDistilled Basalt (n=4, t=0,7) | 60,42 % | 66,67 % (maj@4) | 83,33 % (pass@4) | 0,0 % | 6.380 |
| Dory2.0-4B@k4 Profesor (n=1, greedy) | 75,00 % | — | — | 0,0 % | 4.920 |

**Matemáticas de competición estándar (100 problemas)**

| Sistema | pass@1 | mayoría | pass@N | Truncamiento | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Original Cascade-3 Basalt (n=8, t=0,7) | 95,75 % | 97,00 % (maj@8) | 98,00 % (pass@8) | 1,38 % | 886 |
| DoryDistilled Basalt (greedy n=1) | 97,00 % | — | — | 0,0 % | 1.150 |

**Código (ejecución en sandbox, greedy)**

| Modelo | HumanEval pass@1 | MBPP clean pass@1 | Notas |
|---|---:|---:|---|
| DoryDistilled Basalt | 70,73 % (116/164) | 73,78 % (121/164) | Cuantización MlpNVFP4 |
| DoryDistilled GGUF (Q4_K_M) | 81,71 % (134/164) | 75,61 % (124/164) | Capas de respaldo Q5_0/Q8_0 |

No hay datos de MMLU, GSM8K ni benchmarks de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada: 17,84 GiB (pack NVFP4 denso, el más rápido) o 18,43 GiB (pack MXFP8, fidelidad recomendada), incluyendo DFlash 2.
- GPU recomendada: RTX 5090 (Blackwell, sm_120/sm_121) es el hardware usado por el autor para todas las mediciones. Es requisito que la tarjeta principal sea Blackwell.
- Cabe en GPU de consumo: sí, en RTX 5090; no hay datos para otras tarjetas de consumo.
- Opciones de despliegue: motor Basalt (formato `.basalt`, con endpoints OpenAI en las pruebas del autor) para los packs Basalt; llama.cpp para la variante GGUF Q4_K_M.
- Rendimiento medido (RTX 5090, por petición): 648 tok/s en el original y 507 tok/s en el destilado en el conjunto estándar de matemáticas; el destilado usa más tokens medios (1.150 frente a 886). El rendimiento con DFlash 2 está habilitado en las mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento matemático (según autor) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| DoryDistilled Basalt (este modelo) | 30B totales / 3B activos | no disponible | 60,42 % pass@1 en olimpiada; 97,00 % en estándar | openmdw-1.1 | Hugging Face, Basalt y GGUF |
| Original Cascade-3-30B-A3B Basalt | 30B totales / 3B activos | no disponible | 44,72 % pass@1 en olimpiada; 95,75 % en estándar | openmdw-1.1 | Hugging Face, Basalt |
| Dory2.0-4B (profesor, k=4) | 4B (iterativo, 4 bucles) | no disponible | 75,00 % pass@1 en olimpiada (greedy) | no disponible | Hugging Face, NVFP4 Basalt |
| Cascade-3-30B-A3B-DFlash2 | 30B totales / 3B activos | no disponible | no disponible | openmdw-1.1 (según base) | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no hay información publicada sobre sesgos sociales, de género o de idioma.
- Riesgo de alucinación: no se cuantifica; el autor solo reporta tasas de truncamiento y precisión en matemáticas y código, no en generación abierta.
- Limitaciones de idioma: los idiomas soportados figuran como no disponibles; los benchmarks del autor son en inglés y el entrenamiento de destilación se centra en matemáticas verificadas.
- Restricción de hardware: el pack principal requiere una GPU Blackwell (sm_120/sm_121) como tarjeta principal; no es desplegable en Ampere, Ada Lovelace ni Hopper sin usar la variante GGUF.
- Licencia: openmdw-1.1 no es una licencia totalmente abierta al uso comercial sin condiciones; es necesario revisar sus términos antes de producción.
- La variante GGUF muestra mejores puntuaciones de código que la Basalt en las pruebas del autor (81,71 % frente a 70,73 % en HumanEval), lo que sugiere que la cuantización Basalt penaliza tareas de código pese a su ventaja en matemáticas y velocidad.
- Los números de benchmark proceden de un único autor con conjuntos propios no verificados de forma independiente; la reproducibilidad externa no está establecida.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta, por lo que el modelo carece de validación de la comunidad.

## Enlaces

- Pack Basalt: https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-Basalt
- Variante GGUF: https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-GGUF
- Pack Basalt original (referencia): https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-Basalt
- Modelo base NVIDIA: nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base DFlash 2: leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Licencia: https://openmdw.ai/license/1-1/
