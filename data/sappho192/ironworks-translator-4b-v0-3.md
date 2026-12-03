# sappho192/ironworks-translator-4b-v0.3

## Resumen

Ironworks Translator 4B v0.3 es un modelo de traducción especializado, desarrollado por sappho192, orientado a la traducción en tiempo real del chat y los diálogos de PNJ del videojuego Final Fantasy XIV. Se construye como un ajuste fino (LoRA SFT más fusión por capas y alineamiento por preferencias CPO-SimPO) sobre el modelo multilingüe xiaomi-research/MiLMMT-46-4B-v1.0, que emplea la arquitectura Gemma 3. El resultado se distribuye únicamente en formato GGUF cuantizado para su uso con llama.cpp.

El modelo resuelve un problema muy concreto: la traducción de mensajes cortos entre coreano, japonés, inglés, alemán y francés manteniendo la terminología propia de FFXIV (glosario) y el registro de habla de cada personaje (estilos como 해요체). Incorpora un contrato de prompt explícito que permite condicionar la traducción mediante bloques `Style:` y `Glossary:`, algo poco habitual en modelos de traducción genéricos.

Con 3.880.263.168 parámetros (aproximadamente 3,9 mil millones) y un repositorio de 7,0 GB, la versión por defecto es una cuantización imatrix Q5_K_M de 2,64 GiB que, según el autor, iguala o supera el control de estilo de la variante Q8_0 consumiendo 1,21 GiB menos de VRAM. Es relevante ahora porque demuestra un flujo completo de especialización (SFT, fusión por capas y alineamiento por preferencias) sobre un modelo base pequeño y desplegable en GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, según el modelo base MiLMMT-46-4B-v1.0) |
| Parámetros totales | 3.880.263.168 (≈3,9 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: imatrix Q5_K_M (por defecto) y Q8_0 |
| Idiomas soportados | Coreano (ko), japonés (ja), inglés (en), alemán (de), francés (fr) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | GGUF (llama.cpp); el repo no incluye safetensors, aunque el conteo de parámetros proviene de ellos |

## Arquitectura y entrenamiento

El modelo parte de MiLMMT-46-4B-v1.0, un modelo multilingüe de la familia Gemma 3 con unos 3,9 mil millones de parámetros. Sobre esa base, el autor aplica un ajuste fino LoRA SFT condicionado por glosario, estilo de habla de PNJ y contexto, seguido de una fusión por capas (layer-wise merge) que preserva la sintaxis multilingüe de las capas inferiores (JA/EN/DE/FR a KO y KO a JA/EN) mientras maximiza el control de glosario y estilo en las capas superiores. El autor reporta que esta fusión eleva una métrica interna de 0,84 a 1,00.

La innovación principal de la v0.3 es el alineamiento por preferencias on-policy CPO-SimPO (etiqueta `a50`), que según el autor rompe el techo del SFT de 8 registros (85,0 %) hasta 91,3 % (73/80) en imatrix Q5_K_M y 90,0 % (72/80) en Q8_0, manteniendo 0/24 regresiones multilingües generales mediante anclas KL on-policy en 6 direcciones. Las cuantizaciones se generan directamente desde bf16 sin pérdida usando matrices de importancia (llama-imatrix) calculadas con datos de FFXIV y multilingües. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Traducción multilingüe entre coreano, japonés, inglés, alemán y francés en el contexto de FFXIV.
- Condicionamiento por glosario: aplicación de terminología específica mediante el bloque `Glossary:` (por ejemplo, "Waking Sands => 모래의 집").
- Control de estilo de habla: selección de registro mediante el bloque `Style:` (por ejemplo, 해요체), con control de 8 vías evaluado en 73/80 casos.
- Condicionamiento conjunto de estilo y glosario: 24/24 de cumplimiento conjunto según el autor.
- Desambiguación léxica y de pronombres por contexto: 13/16 (5/8 pares contrafactuales) con 0/15 de filtración de contexto distractorio.
- Traducción bidireccional: JA/EN/DE/FR a KO y KO a JA/EN.
- Modo de compleción cruda (raw completion): sin plantilla de chat, sin tokens especiales y sin `<bos>`.
- Decodificación determinista recomendada (temperature=0.0, top_k=1), adecuada para traducción reproducible.

## Casos de uso

- Traducción de chat en tiempo real en Final Fantasy XIV: integrado en IronworksTranslator, el modelo traduce mensajes cortos de jugadores entre los cinco idiomas soportados con baja latencia gracias a su tamaño de 3,9 B y a la cuantización Q5_K_M de 2,64 GiB.
- Traducción de diálogos de PNJ con estilo preservado: el bloque `Style:` permite reproducir el registro de habla de cada personaje (formal, informal, etc.), útil para mantener la caracterización en la localización.
- Localización con glosario controlado: el bloque `Glossary:` garantiza que nombres propios, lugares y términos del juego se traduzcan de forma consistente, evitando variaciones no deseadas en textos de comunidad o wikis.
- Herramientas de accesibilidad para jugadores: subtitulado traducido de conversaciones en partidas multijugador con hablantes de distintos idiomas, desplegable en GPU de consumo.
- Investigación en traducción especializada: sirve como caso de estudio de especialización por SFT más alineamiento CPO-SimPO sobre un modelo base pequeño, con métricas internas reproducibles.
- Despliegue local en entornos con VRAM limitada: al ejecutarse con llama.cpp en unos 3,6 GB de VRAM (Q5_K_M), puede integrarse en aplicaciones de escritorio o complementos de juego sin infraestructura en la nube.
- Evaluación de control de estilo en traducción automática: el conjunto de 80 casos de control de estilo de 8 vías permite comparar estrategias de condicionamiento entre modelos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el GGUF cuantizado real, con decodificación greedy (paso 0):

| Métrica | imatrix Q5_K_M (por defecto) | Q8_0 |
|---|---|---|
| Fallos de estabilidad (bucles/deriva/vacío/truncado/fugas de etiqueta, 182 casos) | 0 / 182 | 0 / 182 |
| Hold-out `eval.jsonl` (con glosario) | 9 / 9 | 9 / 9 |
| Inserciones falsas por distractores | 0 / 25 | 0 / 25 |
| Intercambios contrafactuales de glosario | 16 / 16 (8/8) | 16 / 16 (8/8) |
| Cumplimiento conjunto `Style:` + `Glossary:` | 24 / 24 | 24 / 24 |
| Control contrafactual de estilo de 8 vías | 73 / 80 (91,3 %) | 72 / 80 (90,0 %) |
| Desambiguación de contexto Gate 6 / filtración | 13 / 16 (5/8) · 0 / 15 | 13 / 16 (5/8) · 0 / 15 |
| Regresiones multilingües generales (24 casos) | 0 / 24 | 0 / 24 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 3,6 GB para imatrix Q5_K_M y unos 5,0 GB para Q8_0, según el autor.
- GPU recomendadas: cualquier GPU con al menos 4-5 GB de VRAM para Q5_K_M; el autor menciona explícitamente la GTX 1060 para la variante de 1B, lo que sugiere que la de 4B requiere algo más de margen.
- Cabe en GPU de consumo: sí, con la cuantización Q5_K_M en tarjetas de 4 GB o más; para GPUs de muy baja VRAM el autor remite a sappho192/ironworks-translator-1b-v0.3 (1,00 GiB en Q8_0).
- Opciones de despliegue: llama.cpp (formato nativo GGUF); el repo está etiquetado como compatible con endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Ironworks Translator 4B v0.3 | ≈3,9 B | No disponible | ko, ja, en, de, fr | Gemma | GGUF (Q5_K_M, Q8_0) | Especializado en FFXIV con glosario y estilo; 91,3 % de control de estilo en Q5_K_M |
| xiaomi-research/MiLMMT-46-4B-v1.0 | ≈4 B (base) | No disponible | Multilingüe (46 idiomas según el nombre) | No disponible en esta ficha | No disponible | Modelo base sin especialización en FFXIV ni condicionamiento por glosario/estilo |
| sappho192/ironworks-translator-1b-v0.3 | ≈1 B | No disponible | No disponible | Gemma | GGUF (Q8_0, 1,00 GiB) | Variante ligera para GPUs de baja VRAM; 90,0 % de control de estilo |

## Limitaciones y advertencias

- El modelo está especializado en el dominio de Final Fantasy XIV; su rendimiento fuera de ese contexto (texto general, técnico o literario) no está evaluado y puede degradarse.
- El contrato de prompt es estricto (compleción cruda, sin plantilla de chat ni `<bos>`); usarlo con plantillas de chat estándar puede producir resultados incorrectos.
- La decodificación recomendada es determinista (temperature=0.0, top_k=1); no se documenta el comportamiento con muestreo estocástico.
- Solo se distribuyen dos cuantizaciones GGUF; no hay pesos en safetensors ni bf16 en el repositorio, lo que limita el reajuste fino directo desde este repo.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de un despliegue en producción.
- No se documentan sesgos específicos ni tasas de alucinación; las métricas de estabilidad (0/182 fallos) son internas del autor y no equivalen a una evaluación independiente.
- La cobertura de idiomas se limita a cinco lenguas; no hay soporte documentado para español ni para otras lenguas.
- La desambiguación de contexto es parcial (13/16, 5/8 pares contrafactuales), por lo que puede fallar en casos ambiguos de pronombres o referencias.
- No se dispone de información sobre la longitud de contexto, lo que impide garantizar el comportamiento en conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sappho192/ironworks-translator-4b-v0.3
- Modelo base: https://huggingface.co/xiaomi-research/MiLMMT-46-4B-v1.0
- Variante ligera 1B: https://huggingface.co/sappho192/ironworks-translator-1b-v0.3
- Repositorio de la aplicación IronworksTranslator: https://github.com/sappho192/IronworksTranslator
