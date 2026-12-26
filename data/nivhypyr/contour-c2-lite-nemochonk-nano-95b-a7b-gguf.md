# nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF

## Resumen

Contour C2 Lite es una cuantización GGUF de precisión mixta del modelo NemoChonk Nano 95B-A7B Preview de Mistral, publicada por el usuario nivhypyr (Nived Rajendran). Ocupa 29,40 GB, incluida una cabeza de predicción multi-token (MTP) de 1,13 GB que agiliza la generación mediante decodificación especulativa. El modelo base es un transformer MoE de 95.000 millones de parámetros totales con 7.000 millones activos por token, según la nomenclatura 95B-A7B.

La relevancia de esta publicación radica en que comprime un MoE de ese calibre en menos de 30 GB asignando bits de forma no uniforme: los expertos de las capas down reciben desde 1 bit hasta 3 bits, mientras que embeddings, atenciones lineales y capas densas conservan 4, 5, 6 u 8 bits. De este modo el modelo cabe en un Mac de 64 GB (805 GB/s de ancho de banda en M5 Max) o en GPUs de 16 a 24 GB con offload parcial, con un techo arquitectónico de contexto de 1.048.576 posiciones.

La model card reporta 76,37 tokens/s en tres pruebas de 4K con la MTP desactivada sobre un M5 Max, y una prueba sintética de 1.044.464 tokens de entrada. Es, además, compatible con llama.cpp, vLLM y Ollama, y admite visión mediante un proyector separado de 3,38 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de Mistral con 32 capas de atención lineal y 8 capas de atención completa; incluye capa MTP |
| Parametros totales | 95B (nomenclatura del base; recuento sin verificar) |
| Parametros activos | 7B (nomenclatura 95B-A7B) |
| Longitud de contexto | 1.048.576 posiciones (1,05M); pruebas amplias de recuperación hasta 32K y una prueba sintética de 1.044.464 tokens |
| Tipos de cuantizacion | Mezcla de IQ1_S, IQ2_XXS, IQ2_XS, Q2_K, IQ3_XXS, Q4_K, IQ4_XS, Q5_K, Q6_K, Q8_0 y F32 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (otros) |
| Formato de pesos | GGUF (29,38 GB; repo de 29,6 GB) |

Distribución por categoría del archivo: 1 bit (7,1 % de expertos activos, 1,26 GB), 2 bits (80,4 %, 20,30 GB), 3 bits (12,5 %, 4,32 GB), 4 bits (1,13 GB), 5 bits (1,70 GB), 6 bits (0,32 GB), 8 bits (0,17 GB) y 32 bits (0,19 GB).

## Arquitectura y entrenamiento

El modelo base, NemoChonk Nano 95B-A7B Preview, está enmarcado en el ecosistema Mistral 5. Su arquitectura combina 28 capas con expertos MoE con un bloque de atención híbrido: 32 capas con atención lineal y 8 capas con atención completa, lo que permite alcanzar el límite arquitectónico de 1.048.576 posiciones sin un coste cuadrático por token. Dispone de 4 capas densas, expertos compartidos, gates de atención y router, además de la mencionada cabeza MTP de 1,13 GB.

Sobre el entrenamiento no hay información en la model card: se desconoce el número de tokens, la composición del dataset y si hubo RLHF, DPO o similares. Tampoco se documenta el procedimiento concreto de cuantización salvo la tabla de asignación de bits por tipo de peso. La innovación principal de esta publicación es el esquema de bits escalonado por relevancia de componente: los expertos down de 4 capas se cuantizan a 1 bit e incrementan gradualmente hasta 3 bits, mientras que los tensores críticos (embeddings, salida, queries, valores de las capas lineales, gates de atención) se conservan en 5, 6 u 8 bits, minimizando la pérdida por cuantización típica de los MoE a baja precisión.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones largas, con un contexto verificado de decenas de miles de tokens y un límite arquitectónico de 1.048.576 posiciones.
- Programación y generación de código: la model card reporta 154 de 164 tareas superadas en el conjunto completo de HumanEval+ y la construcción de un juego jugable en OpenCode a partir de especificaciones y pruebas ocultas (~53 minutos, hasta 260.221 tokens de contexto).
- Razonamiento matemático y de dominio (GPQA Diamond, GSM8K e IFEval medidos en subconjuntos, sin cifras publicadas).
- Construcción de herramientas y planificación multi-paso: generó un planificador de rutas funcional que reduce un recorrido de 24 paradas de 1.400 a 430 en una sola petición (uno de seis prompts no devolvió página).
- Multilingüismo: no disponible; los idiomas no están declarados.
- Visión: opcional mediante un proyector (mmproj) separado de 3,38 GB, con tres preguntas sobre imagen respondidas 3/3 a 32K de contexto (prueba ligera del autor).
- Decodificación especulativa mediante la cabeza MTP integrada, que acelera la generación.
- Compatibilidad con endpoints convencionales y ejecución en llama.cpp, vLLM y Ollama.

## Casos de uso

- Asistente de programación con contexto de repositorio completo: la ventana de 1.048.576 posiciones permite cargar ficheros enteros, pruebas ocultas y especificaciones sin trocear; adecuado para agentes tipo OpenCode, como demuestra la propia model card.
- Atención al cliente multi-turno con memoria persistente: el modelo puede mantener conversaciones extensas con historial íntegro sin técnicas de resumen, dentro de las 1.048.576 posiciones del contexto.
- Planificación de rutas y optimización logística: el ejemplo de la card (reducción de 1.400 a 430 en un recorrido de 24 paradas) muestra aptitud para resolver problemas combinatorios generando y ejecutando código a partir de una petición.
- Análisis de documentos largos con tablas y cálculos: la prueba sintética de 1.044.464 tokens con 3/3 hechos y 3/3 cálculos correctos es representativa de tareas de extracción y razonamiento sobre corpus extensos.
- Copiloto de desarrollo en pipelines de CI: al soportar tool calling y generación de código, puede integrarse en revisión automatizada de parches y reparación de fallos de pruebas.
- VQA o análisis de capturas y diagramas técnicos: con el proyector de visión añadido (3,38 GB) y llama.cpp, es viable en un entorno local para triaje de imágenes.
- Despliegue local en estaciones de trabajo: con menos de 30 GB en disco y carga parcial en GPU, permite uso offline en Mac con chip Apple y en equipos con RTX 5060 (8 GB), RTX 3090 (24 GB) o RX 9070 XT (16 GB), según reportes de comunidad citados por el autor.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| HumanEval+ (conjunto completo) | 154/164 | No especificado hardware |
| GPQA Diamond | subconjunto; cifra no publicada | — |
| GSM8K | subconjunto; cifra no publicada | — |
| IFEval | subconjunto; cifra no publicada | — |
| Contexto extremo | 1.044.464 tokens, 3/3 hechos y 3/3 cálculos | 50,5 minutos de lectura del prompt; scoring tras eliminar marcador de fin del cliente |
| Recuperación amplia | hasta 32K | — |
| Velocidad generativa | 76,37 tokens/s (media de tres pruebas de 4K), MTP desactivada | M5 Max de 64 GB, 805 GB/s |
| Memoria pico | menos de 30 GB | Tres pruebas de 4K en el mismo equipo |
| Construcción del juego Small Hours | 18/20 reglas, 20/20 tras reparación; 260.221 tokens de contexto; 53 min | OpenCode offline |
| Planificador de rutas | 1.400 → 430 en 24 paradas; 1 de 6 prompts sin página | — |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Tamaño del archivo: 29,38 GB (flujo de 29,6 GB en el repo), por lo que el almacenamiento mínimo ronda 30-32 GB libres.
- VRAM: con 29,4 GB de pesos no cabe íntegro en GPUs de 24 GB; el autor solo ha probado en un Mac de 64 GB con carga en memoria unificada, donde las tres pruebas de 4K mantuvieron la memoria pico por debajo de 30 GB.
- GPUs reportadas por la comunidad (no verificadas por el autor): NVIDIA RTX 5060 de 8 GB, NVIDIA RTX 3090 de 24 GB y AMD Radeon RX 9070 XT de 16 GB, todas con llama.cpp y probablemente offload híbrido.
- Hardware recomendado: Apple Silicon M5 Max de 64 GB (referencia del autor); equipos con 32 GB o más de VRAM para uso cómodo; añadir 3,38 GB si se usa el proyector de visión.
- Despliegues: llama.cpp (soporte de MTP y mmproj), GGUF consistente con Ollama y vLLM; tambien endpoints compatibles.
- Rendimiento: 76,37 tokens/s en contexto de 4K en M5 Max; latencia de prefill extremadamente alta en contextos de un millón de tokens (50,5 minutos para 1.044.464 tokens en la prueba sintética).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Contour C2 Lite | 95B totales / 7B activos | 1.048.576 | 29,38 GB | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| Contour C2 Regular | no disponible | no disponible | 38,80 GB | no disponible | GGUF en Hugging Face (nivhypyr) |
| Contour C1 | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face (nivhypyr) |
| NemoChonk Nano 95B-A7B Preview (base) | 95B totales / 7B activos | no disponible | no disponible | licencia del ecosistema Mistral 5 | Peso original en mistralai/NemoChonk-Nano-95B-A7B-Preview |

No hay más modelos comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 1-3 bits en la mayoría de los expertos introduce pérdida de calidad respecto al modelo base; las pruebas reportadas (HumanEval+, GPQA, GSM8K, IFEval) son parciales o en subconjuntos, lo que limita la fiabilidad de las afirmaciones.
- Riesgo de alucinación esperable en modelos cuantizados agresivamente, especialmente en tareas de razonamiento matemático y factual.
- Las pruebas de contexto extremo (1.044.464 tokens) corresponden a un único caso sintético; el propio autor indica que la recuperación amplia se validó hasta 32K.
- El planificador de rutas falló en uno de cada seis prompts, y el juego de demostración requirió varias rondas de reparación (de 18/20 a 20/20 en reglas; páginas de 5/6 a 6/6 antes de sumar 13+17+21 puntos).
- Los datos de ejecución en Windows/NVIDIA/AMD son informes de terceros sin verificar; el autor solo ha probado en un Mac.
- La licencia mistral-5-ecosystem-open-weight-license debe revisarse antes de uso comercial: el modelo base es "no disponible" en cuanto a términos concretos en esta ficha.
- No hay información sobre idiomas soportados, sesgos, evaluación de seguridad ni datos de entrenamiento; no se puede garantizar su comportamiento fuera del dominio probado.
- La ruta de visualización es experimental (3 preguntas de prueba), no apta para producción sin evaluación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF
- Descarga del GGUF: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF/resolve/main/Contour-C2-Lite-95B-A7B-MTP.gguf?download=true
- Especificaciones separadas: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF/blob/main/LITE_SPECS_MODEL_CARD.md
- Resultados completos: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF/tree/main/results
- Vídeos de demostración: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF/blob/main/demos/VIDEOS.md
- Contour C2 Regular: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF
- Contour C1: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil del autor: https://huggingface.co/nivhypyr
