# WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-v3

## Resumen

Este artefacto es una conversión al formato propietario NInfer v3 del modelo Gemma 4 31B it en su variante "heretic" (descen sorada mediante abliteración), cuantizada a IQ4_XS con imatrix por mradermacher y empaquetada junto con dos drafters de decodificación especulativa: DFlash y DSpark. El autor del empaquetado es WaveCut, mientras que el tune heretic original es de coder3101 y el modelo base es Gemma 4 31B it de Google. El objetivo es ofrecer inferencia acelerada del modelo sin censura en GPUs de consumo como la RTX 3090, aprovechando la decodificación especulativa por bloques.

La arquitectura subyacente es un transformer denso de 31B parámetros con 60 bloques de anchura 5376 (50 de atención de ventana deslizante y 10 de atención completa), MLP GeGLU denso de anchura 21.504 y cabecera atada. La conversión preserva byte a byte los bloques del GGUF original (no hay recuantización del modelo principal), mientras que las proyecciones de los drafters se almacenan en 8 bits. El resultado es un único fichero `.ninfer` de 18,89 GiB con 950 parámetros distribuidos en 784 objetos.

La relevancia actual radica en dos factores: por un lado, la posibilidad de ejecutar un modelo de 31B descensurado con aceleración especulativa en hardware de consumo; por otro, la integración de dos drafters complementarios (uno entrenado específicamente para el tune heretic y otro para el Gemma 4 original) que permiten elegir el compromiso entre velocidad y fidelidad de las propuestas. Es un artefacto muy especializado, orientado a usuarios de NInfer-all, no a un uso genérico con llama.cpp u otros runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (60 bloques: 50 sliding-window, 10 full-attention), MLP GeGLU denso |
| Parametros totales | 31B (modelo principal); drafters adicionales no cuantificados en la ficha |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; los bloques sliding-window operan sobre 2.048 posiciones |
| Tipos de cuantizacion | Modelo principal: IQ4_XS (240 tensores), Q6_K (1), Q8_G32 (72), BF16 (46), FP32 (421); drafters: proyecciones Q8_G32 (8 bits, grupos de 32, escalas FP16), normas BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v3); el GGUF de origen no se incluye |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B it de Google, un transformer denso con 60 bloques de anchura 5376, de los cuales 50 emplean atención de ventana deslizante y 10 atención completa, con un MLP GeGLU de anchura 21.504 y cabecera atada a la tabla de tokens. Sobre esta base, coder3101 aplicó una abliteración (tune "heretic") que elimina la mayoría de los rechazos del modelo original: su model card reporta 15 rechazos de 100 prompts de prueba frente a 99 de 100 del modelo de Google, con una divergencia KL de 0,0434 respecto a este último en la versión BF16. Estas métricas no se han vuelto a medir sobre este fichero concreto.

La innovación técnica del artefacto es la incorporación de dos drafters de decodificación especulativa por bloques. El DFlash drafter consta de cinco capas de anchura 5376 (cuatro de ventana deslizante sobre 2.048 posiciones y una de atención completa), MLP de anchura 10.752 y 64 cabezas de consulta sobre 8 cabezas KV de 128. Lee los estados ocultos del modelo tras los bloques 1, 12, 23, 35, 46 y 57 y propone un bloque de 16 posiciones en una sola pasada por la cabecera atada, con soft cap de 30. El DSpark drafter comparte el mismo backbone pero fue reentrenado por Hikari07jp a partir del DFlash de z-lab para el Gemma 4 original, añadiendo una cabeza Markov de rango 256 con dos tablas BF16 de 262.144 × 256 que condicionan cada propuesta en la anterior. La conversión no recuantiza el modelo principal: cada matriz conserva los bloques del GGUF byte a byte. El tokenizador incorpora la remediación de tokens glitch que Google aplicó a los Gemma 4 E2B, E4B y 12B, y la plantilla de chat es la canónica de Google con las correcciones para turnos de tool calling.

## Capacidades

- Generación de texto y razonamiento general, heredados del Gemma 4 31B it base.
- Generación de código y matemáticas, aunque sin benchmarks publicados para esta variante.
- Respuestas sin censura: el tune heretic elimina la mayoría de los rechazos del modelo original.
- Decodificación especulativa por bloques mediante los drafters DFlash y DSpark, con selección de uno u otro por ejecución (`--spec dflash` o `--spec dspark`).
- Soporte de tool calling y function calling a través de la plantilla de chat canónica de Google, con las correcciones para turnos de herramientas.
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada.
- Sin soporte de visión, audio ni modo thinking documentado en esta ficha.

## Casos de uso

- Inferencia local acelerada en RTX 3090: el artefacto está empaquetado explícitamente para esta GPU con NInfer-all, de modo que un usuario con 24 GB de VRAM puede ejecutar un modelo de 31B cuantizado a IQ4_XS con decodificación especulativa activada.
- Generación de texto sin restricciones para investigación: al eliminar la mayoría de los rechazos, sirve para estudiar el comportamiento del modelo en dominios donde el Gemma original se niega a responder, siempre con salvaguardas propias por delante.
- Evaluación de decodificación especulativa: permite comparar el rendimiento de dos drafters distintos (DFlash entrenado para el tune heretic y DSpark entrenado para el original) sobre el mismo modelo principal, útil para estudiar la transferibilidad de los drafters entre tunes.
- Asistentes conversacionales multi-turno: la plantilla de chat canónica de Google con correcciones de tool calling permite integrar el modelo en flujos de conversación con llamadas a herramientas.
- Prototipado de pipelines de agentes: el soporte de tool calling y la ventana deslizante de 2.048 posiciones por bloque permiten construir agentes de varios pasos en local, aunque con limitaciones de contexto que conviene medir.
- Fine-tuning y experimentación sobre artefactos NInfer: al preservar los bloques del GGUF byte a byte, el fichero sirve como referencia para validar conversiones y comparar la fidelidad de la cuantización IQ4_XS frente al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta las métricas de abliteración del tune original (15 rechazos de 100 prompts frente a 99 de 100 del modelo de Google, KL de 0,0434 en BF16), que no se han vuelto a medir sobre este fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `.ninfer` ocupa 18,89 GiB, por lo que se necesita al menos esa cantidad de VRAM para cargarlo completo; con overhead de runtime, conviene disponer de 20-22 GB.
- GPU recomendadas: RTX 3090 (24 GB) es el objetivo declarado por el autor; también cabría en RTX 4090 (24 GB), A100 (40/80 GB) y H100.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090; no cabe en GPUs de 16 GB o menos sin offloading.
- Opciones de despliegue: exclusivamente NInfer-all, rama `master` de iamwavecut/ninfer-all, en el commit `3516fe5e` o posterior (PR #517). Las builds anteriores desde `ce57d546` ejecutan el fichero solo con decodificación plana y fallan al arrancar con `--spec dflash` o `--spec dspark`. No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la decodificación especulativa por bloques de 16 posiciones debería reducir el número de pasos por token generado, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-v3 | 31B | No disponible (sliding-window de 2.048) | IQ4_XS + Q8_G32 + BF16 | Apache 2.0 | NInfer-all exclusivamente |
| mradermacher/gemma-4-31B-it-heretic-i1-GGUF | 31B | No disponible | IQ4_XS y otras variantes GGUF | Apache 2.0 | llama.cpp y derivados |
| coder3101/gemma-4-31B-it-heretic | 31B | No disponible | BF16 | Apache 2.0 | Transformers, vLLM, TGI |
| google/gemma-4-31B-it | 31B | No disponible | BF16 y cuantizaciones de la comunidad | Gemma 4 license | Múltiples runtimes |

La diferencia principal frente a las alternativas es el formato propietario NInfer y la integración de drafters especulativos; a cambio, pierde portabilidad y no puede ejecutarse en los runtimes estándar.

## Limitaciones y advertencias

- El modelo está descensurado por abliteración: responde a solicitudes que el Gemma original rechaza. Es imprescindible colocar salvaguardas propias por delante en cualquier despliegue.
- La abliteración puede degradar capacidades generales; la divergencia KL de 0,0434 respecto al original sugiere un cambio medible en la distribución de salida, aunque no se han publicado evaluaciones de calidad sobre esta variante.
- Riesgo de alucinación inherente a los modelos de 31B, sin mitigaciones específicas documentadas.
- La licencia declarada es Apache 2.0, pero el `license_link` apunta a la licencia de Gemma 4 de Google; conviene verificar las condiciones reales de uso comercial del modelo base antes de producción.
- Compatibilidad muy restringida: solo funciona con NInfer-all en el commit `3516fe5e` o posterior; las builds anteriores fallan con los drafters y solo admiten decodificación plana.
- Los drafters requieren selección explícita por ejecución; cada ejecución carga solo el drafter indicado, no ambos.
- El idioma y la longitud de contexto no están documentados de forma explícita en la información proporcionada.
- El fichero no incluye el GGUF original ni los pesos en safetensors; la reproducibilidad depende de descargar las fuentes externas en las revisiones exactas indicadas en la model card.
- El modelo tiene muy poca tracción (118 descargas, 1 like) y fue creado y actualizado el mismo día, lo que limita la validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-v3
- Modelo base (GGUF): https://huggingface.co/mradermacher/gemma-4-31B-it-heretic-i1-GGUF
- Tune heretic original: https://huggingface.co/coder3101/gemma-4-31B-it-heretic
- Gemma 4 31B it de Google: https://huggingface.co/google/gemma-4-31B-it
- DFlash drafter: https://huggingface.co/manateelazycat/Gemma-4-31B-IT-Heretic-Draft-DFlash
- DSpark drafter: https://huggingface.co/Hikari07jp/DSpark-Gemma-4-31B-draft
- DFlash drafter original de z-lab: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- NInfer (repositorio original): https://github.com/Neroued/ninfer
- NInfer-all (fork con soporte de drafters): https://github.com/iamwavecut/ninfer-all
- Commit requerido: https://github.com/iamwavecut/ninfer-all/commit/3516fe5e3e262c3d3733d5ad1a6222a5e669747a
- PR #517: https://github.com/iamwavecut/ninfer-all/pull/517
- Documentación de conversión de Gemma 4: https://github.com/iamwavecut/ninfer-all/blob/master/docs/gemma4.md#converting
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
