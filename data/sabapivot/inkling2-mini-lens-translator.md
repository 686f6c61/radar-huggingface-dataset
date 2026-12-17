# SabaPivot/inkling2-mini-lens-translator

## Resumen

`SabaPivot/inkling2-mini-lens-translator` es un conjunto de traductores de lente (lens translators) de baja categoría entrenados sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer con núcleo iterado ("looped") que ejecuta su bloque central tres veces. El repositorio no contiene un modelo generativo, sino los pesos de diez traductores que permiten leer representaciones intermedias de Inkling antes de que el modelo escriba el token final. El autor, SabaPivot, lo presenta como su propuesta para el reto Looped Lens Challenge, con resultados publicados de 380/390 preguntas correctas (97,50 % de puntuación oficial) en la fase 1.

La relevancia técnica reside en que Inkling mezcla sus estados de forma distinta en cada pasada del núcleo, lo que complica la interpretabilidad mecanicista estándar. La lente propuesta elige diez puntos de lectura repartidos entre la pasada 2 (capas 13-17) y la pasada 3 (capas 10, 12, 14-16, con etiquetas 25-29, 34, 36, 38-40) y entrena un traductor afín de baja categoría que proyecta el estado oculto normalizado a un espacio donde las capas restantes congeladas decodifican el concepto intermedio (por ejemplo, la palabra que rima). El repositorio ocupa 0,4 GB y se distribuye en formato safetensors bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductores de lente de baja categoría (afines al tuned lens) sobre un transformer con núcleo iterado de tres pasadas (modelo base `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | No disponible (el repo de 0,4 GB contiene diez traductores, no el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`runon_dec05_c10adm.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no es un modelo de lenguaje sino un conjunto de traductores de lente. Cada traductor es un pariente de baja categoría del traductor afín del tuned lens: dada una activación oculta normalizada `x = h / r` con `r = sqrt(mean(h²) + 1e-6)`, aplica una corrección de baja categoría `(xU)V`, un sesgo `c` y una escala `s` para producir `z = s · r[x + (xU)V + c]`. Los diez traductores se entrenan de forma que las capas restantes congeladas de Inkling decodifiquen el concepto intermedio a partir de `z`, usando entropía cruzada y una penalización de margen contra la respuesta final. Siguiendo a J++, se descartan los tokens sin letras ni dígitos durante el entrenamiento.

Los puntos de lectura están todos en las capas tardías del núcleo: la pasada 2 usa las capas 13-17 y la pasada 3 usa las capas 10, 12 y 14-16 (etiquetas 25-29, 34, 36, 38-40). El entrenamiento empleó los splits de entrenamiento de WebQuestions y SciQ, prompts de estilo WorkspaceBench siguiendo a Gurnee et al. y ejemplos escritos por Inkling siguiendo a Billy1900, mingly y Residual Scream. La décima ubicación (pasada 2, capa 13) y el entrenamiento continuado con prompts de modulación dirigida elevaron las respuestas correctas de 4.353 a 4.409 sobre 5.198 casos locales; con las diez ubicaciones fijas, el entrenamiento continuado subió la puntuación de "hold-in-mind" de 184 a 207 sobre 246.

## Capacidades

- Lectura de conceptos intermedios antes de que Inkling emita el token final, mediante votación de diez ubicaciones de lectura.
- Predicción de palabras que riman en pareados escritos por Inkling: 133/149 pareados reservados fuera de entrenamiento.
- Soporte de evaluación en el reto Looped Lens Challenge (fase 1 pública: 380/390 preguntas, 97,50 % oficial, 507,1 s de ejecución).
- No es un modelo generativo: no produce texto, código ni razonamiento propio; su función es interpretar representaciones internas de `Inkling-2-Mini`.
- No dispone de tool calling, capacidades de agente ni soporte multilingüe documentado.

## Casos de uso

- Interpretabilidad mecanicista de modelos con núcleo iterado: usar los diez traductores para inspeccionar qué concepto (palabra, entidad, respuesta) está codificado en las capas tardías de las pasadas 2 y 3 antes de que Inkling escriba el token final.
- Auditoría de razonamiento en tareas de respuesta a preguntas: aplicar la lente sobre WebQuestions o SciQ para comprobar si la representación intermedia contiene la respuesta correcta antes de la decodificación.
- Investigación en seguridad de modelos: detectar conceptos latentes no verbalizados (por ejemplo, respuestas que el modelo "sabe" pero no emite) mediante la votación de las diez ubicaciones.
- Evaluación comparativa de técnicas de interpretabilidad: reproducir el pipeline del Looped Lens Challenge y comparar la lente de baja categoría frente a restart translators o lecturas a través de la coda de Goodfire.
- Análisis de modulación dirigida: emplear los prompts de modulación dirigida del entrenamiento para estudiar cómo cambian las representaciones intermedias bajo instrucciones específicas.
- Docencia e investigación en circuits: usar los traductores como ejemplo reproducible de tuned lens aplicado a un transformer con pesos compartidos entre pasadas.

## Benchmarks y rendimiento

| Dataset A | Dataset B | Dataset C | Dataset D | Passed | Official score | Runtime |
|---|---|---|---|---|---|---|
| 100/100 | 90/90 | 98/100 | 92/100 | 380/390 | 97.50% | 507.1 s |

Resultados adicionales reportados en la model card: 4.409 respuestas correctas sobre 5.198 casos locales tras añadir la décima ubicación y el entrenamiento continuado (frente a 4.353 antes); 207/246 en "hold-in-mind" con las diez ubicaciones fijas (frente a 184); 133/149 pareados de rima reservados fuera de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio de traductores ocupa 0,4 GB, pero la inferencia requiere cargar el modelo base `Inkling-2-Mini` completo, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `huggingface_hub.hf_hub_download` y `safetensors.torch.load_file` (ejemplo incluido en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card reporta 507,1 s de ejecución para la evaluación completa de la fase 1 (390 preguntas); no se detalla el hardware empleado.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Resultado reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SabaPivot/inkling2-mini-lens-translator | Lente de baja categoría, 10 ubicaciones | Traductores afines por ubicación con votación | 380/390 (97,50 %) en fase 1 pública | MIT | Hugging Face |
| nick-rui/looped-lens-inkling2-mini | Restart translators | Ejecuta todas las capas restantes | No disponible | No disponible | Hugging Face |
| mlyang721/inkling2-gated-translator-lens | Traductor con compuerta | Gated translator lens | No disponible | No disponible | Hugging Face |
| Luciano665/residual-scream-looped-lens | Lente residual | Enfoque residual | No disponible | No disponible | Hugging Face |
| Goodfire (interpretación de Inkling 2 Mini) | Lectura a través de la coda | Análisis de coda | No disponible | No disponible | Blog de investigación |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde preguntas por sí mismo; requiere el modelo base `Inkling-2-Mini` para funcionar.
- Los resultados de 97,50 % corresponden a la fase 1 pública del reto Looped Lens Challenge y a conjuntos de evaluación específicos (A-D), no a una validación general de interpretabilidad.
- Las métricas de "hold-in-mind" y de pareados de rima se obtuvieron sobre conjuntos locales y reservados del autor; no hay validación independiente publicada.
- La lente solo lee en diez ubicaciones concretas de las pasadas 2 y 3; conceptos codificados en otras capas o pasadas quedan fuera de su alcance.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera de los dominios de entrenamiento (WebQuestions, SciQ, WorkspaceBench, pareados de Inkling).
- La licencia MIT permite uso comercial, pero el modelo base `Inkling-2-Mini` tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto de investigación con poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SabaPivot/inkling2-mini-lens-translator
- Pesos enviados (revisión f818df8b): https://huggingface.co/SabaPivot/inkling2-mini-lens-translator/tree/f818df8b0d0f218fdcafe2c23ddbd5e160dcc596
- Leaderboard NDIF Looped Lens Challenge: https://ndif-looped-lens-challenge.hf.space/
- Anuncio de Inkling 2 Mini (Thinking Machines Lab): https://thinkingmachines.ai/news/inkling-2-mini/
- Notas de commit de nick-rui: https://huggingface.co/nick-rui/looped-lens-inkling2-mini/commit/84dcbbf1dd7801ea99ef649ca1b74d78d1673a81
- Model card de mingly: https://huggingface.co/mlyang721/inkling2-gated-translator-lens/blob/5bda620550c0227f5c1f586602c9b9a65a3b0c42/README.md
- Interpretación de Inkling 2 Mini (Goodfire): https://www.goodfire.com/research/interpreting-inkling-2-mini
- Tuned Lens (Belrose et al., arXiv:2303.08112): https://arxiv.org/abs/2303.08112
- J++ Lens (readout filtering): https://github.com/safety-research/jpp_lens
- Verbalizable Representations Form a Global Workspace (Gurnee et al.): https://transformer-circuits.pub/2026/workspace/index.html
- WorkspaceBench: https://github.com/camila-blank/workspace-bench
- Descripción v5 de Billy1900: https://github.com/Billy1900/looped-lens-challenge/blob/9fd976406a0e9a7bc819c841cb51b24e4b1e167f/README.md
- Model card de Residual Scream: https://huggingface.co/Luciano665/residual-scream-looped-lens/blob/2c8263fb709a9a9dff6d5d70f8d43910142449f7/README.md
