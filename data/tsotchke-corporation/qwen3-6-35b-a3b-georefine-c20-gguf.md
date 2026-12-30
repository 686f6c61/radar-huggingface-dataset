# Tsotchke-Corporation/Qwen3.6-35B-A3B-GeoRefine-C20-GGUF

## Resumen

Qwen3.6-35B-A3B-GeoRefine-C20-GGUF es una cuantización GGUF mixta de precisión reducida del modelo Qwen3.6-35B-A3B, publicada por Tsotchke-Corporation. Se trata de un artefacto experimental de archivo (18,63 GiB, 733 tensores) derivado de la variante sin censura `ericpandev/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-bf16`, que a su vez parte de `Qwen/Qwen3.6-35B-A3B` de Alibaba (arquitectura MoE, 34.660.610.688 parámetros de pesos completos).

El modelo está etiquetado como "Uncertified": el autor registra un fallo de la puerta de calidad de código (83,28 % frente al 83,73 % del modelo padre sobre 664 problemas, delta de -0,45 puntos porcentuales; el límite inferior del intervalo de confianza al 95 % es -2,1084, lo que incumple el umbral de -2 puntos por 0,1084 puntos). No obstante, conserva las capacidades conversacionales, de razonamiento y de programación del modelo base, y su reducido tamaño lo hace apto para GPUs de consumo.

Su relevancia radica en que demuestra una asignación mixta personalizada (IQ4_XS dominante con tensores Q5_K, Q6_K, Q8_0 y F32 en expertos enrutados, router y normalizaciones) que permite ejecutar un MoE de ~35B con footprint de 18,63 GiB, aunque con la advertencia explícita de que no existe certificación de calidad completa ni receta pública verificada de runtime.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo `qwen3_5_moe` con layout GGUF DeltaNet; no se detalla el número de capas (los tests internos mencionan 40 capas) |
| Parámetros totales | 34.660.610.688 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF mixto: IQ4_XS dominante (85,19 % de los elementos almacenados), más Q5_K, Q6_K, Q8_0 y F32 |
| Idiomas soportados | inglés, chino y multilingüe (según etiquetas del Hub) |
| Licencia | Apache 2.0 (heredada del modelo padre) |
| Formato de pesos | GGUF (archivo único `Qwen3.6-35B-A3B-GeoRefine-C20-MIXED-IQ4_XS.gguf`, 19.998.783.936 bytes, 733 tensores) |

## Arquitectura y entrenamiento

El artefacto es una cuantización GGUF de precisión mixta sobre un modelo MoE de la familia Qwen3.6. Según el manifiesto de tensores, los expertos enrutados usan tipos Q5_K e IQ4_XS, los expertos compartidos y el readout usan Q8_0, y el router, las normalizaciones y los tensores de estado se mantienen en F32. No se trata, por tanto, de una cuantización uniforme de cuatro bits. El loader nativo del autor (qLLM Metal, modo explícito `gguf-c20`) gestiona el layout DeltaNet y los tipos empaquetados; el binario canónico en el Hub tiene fila de nombre `Qwen3.6-35B-A3B-GeoRefine-C20-MIXED-IQ4_XS.gguf`, distinto del nombre lógico `C20.gguf` que espera el manifiesto original.

No se dispone en la información proporcionada de datos sobre la composición del dataset de entrenamiento del modelo Qwen3.6-35B-A3B original, el número de tokens de entrenamiento ni la existencia de fases de RLHF, DPO o alignamiento específico. La variante intermedia (`Uncensored-HauhauCS-Aggressive-bf16`) indica un ajuste orientado a eliminar rechazos (técnicas de abliteration y ajuste conversacional agresivo), pero el procedimiento exacto no está documentado en la model card suministrada.

## Capacidades

- Generación de texto en modo conversacional multi-turno.
- Razonamiento y resolución de problemas en formato de cadena de pensamiento (etiquetas think, según las etiquetas de modelo de la familia Qwen3).
- Programación: generación y análisis de código, evaluado en la puerta de calidad de código del autor (664 problemas, 83,28 %).
- Capacidad multilingüe con foco en inglés y chino, según las etiquetas del Hub.
- Comportamiento "uncensored" / "abliterated": responde a peticiones que los modelos alineados suelen rechazar, como señala la etiqueta correspondiente y el linaje del modelo padre.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente; el modelo está etiquetado como `reasoning`, pero la card no describe un modo agente.
- Capacidades de visión o audio: no disponibles; el pipeline es `text-generation`.

## Casos de uso

- Evaluación de cuantizaciones GGUF mixtas: investigadores y desarrolladores pueden comparar este artefacto C20 (18,63 GiB) frente a cuantizaciones uniformes del mismo modelo padre para medir el impacto de mantener Q5_K/Q6_K/Q8_0/F32 en router, readout y expertos compartidos.
- Archivo y reproducibilidad: el autor conserva el artefacto con hash SHA-256 fijo y manifiesto de 733 tensores precisamente para inspección y reproducción histórica de experimentos de compresión.
- Despliegue local en GPU de consumo: con 18,63 GiB de pesos en formato GGUF, un usuario con RTX 4090 (24 GB) o similar puede cargar el modelo íntegramente en VRAM usando llama.cpp o LM Studio, algo inviable para un MoE equivalente en bf16.
- Generación de código en entornos sin restricciones de contenido: para tareas de scripting, depuración o generación de código sobre dominios que otros modelos alineados rechazan, siempre que se acepte el fallo registrado de la puerta de calidad (delta -0,45 pp frente al padre).
- Conversaciones multi-turno en inglés y chino: el modelo conserva el soporte multilingüe del base y puede usarse para asistentes conversacionales en esos dos idiomas.
- Experimentación con arquitecturas DeltaNet en GGUF: el loader `gguf-c20` del autor es un caso de estudio de cómo se serializa una arquitectura híbrida MoE/DeltaNet en GGUF, útil para desarrolladores que trabajen en esa capa de infraestructura.

## Benchmarks y rendimiento

La única métrica cuantitativa publicada es el resultado de la puerta de calidad de código ejecutada por el autor:

| Benchmark | Resultado | Referencia |
|---|---|---|
| Coding quality gate (664 problemas) | 83,28 % | Modelo padre: 83,73 % (delta -0,45 pp, IC 95 % [-2,1084, +1,2048]) |

El intervalo inferior (-2,1084) incumple por 0,1084 puntos el umbral registrado de "-2 puntos", razón por la que el artefacto se marca como **FAIL** en esa puerta y como "Uncertified". No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 18,63 GiB de pesos, más la caché KV y buffers de runtime; con cuantizaciones GGUF de llama.cpp se suele requerir ~19-22 GB de memoria total, pero la cifra exacta no está publicada porque la longitud de contexto es no disponible.
- GPU recomendadas: H100, A100 80 GB o A100 40 GB (holgadas), RTX 4090 / RTX 5090 (24-32 GB) al límite de VRAM para pesos y contexto moderado.
- ¿Cabe en GPU de consumo? Sí, al menos en tarjetas con 24 GB o más, siempre que se limite el contexto; no cabe en 12-16 GB sin descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (formato GGUF), LM Studio y Ollama están etiquetados; el runtime qLLM Metal del autor (modo `gguf-c20`) es la referencia interna, pero la receta pública de máquina limpia está pendiente de verificación. vLLM y TGI no están mencionados en la información disponible.
- Latencia y throughput estimados: no disponibles; el rendimiento depende del soporte MoE y DeltaNet del runtime, y no se han publicado cifras de tokens por segundo.
- Compatibilidad: la card advierte explícitamente que "una extensión GGUF no establece compatibilidad con un runtime arbitrario" y que el loader TBE de GeoRefine no es un loader C20.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-GeoRefine-C20-GGUF (este) | 34,66 B totales (MoE) | no disponible | Coding gate 83,28 % (FAIL certificación) | Apache 2.0 | GGUF mixto, 18,63 GiB |
| Qwen3.6-35B-A3B (modelo base) | ~35 B totales (MoE, A3B) | no disponible en la información | no disponible | Apache 2.0 | pesos completos (presumiblemente bf16) |
| Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-bf16 | ~35 B totales (MoE) | no disponible | Coding gate 83,73 % (664 problemas) | Apache 2.0 | bf16, aproximadamente 2× el tamaño del GGUF |
| Cuantizaciones GGUF uniformes estándar de Qwen3.6 MoE | ~35 B totales (MoE) | no disponible | no disponible | Apache 2.0 | IQ4_XS / Q4_K_M uniformes, sin tensores selectivos en F32 |

El principal diferencial de C20 es la asignación selectiva de precisión (mantener F32 en router y normalizaciones, Q8_0 en expertos compartidos), aunque a costa de un fallo documentado en la puerta de calidad de código.

## Limitaciones y advertencias

- **Artefacto sin certificar**: el estado oficial es "Uncertified — recorded coding quality-gate failure"; no existe certificado completo de capacidades.
- **Regresión de calidad demostrada**: el coding gate cae 0,45 pp respecto al modelo padre, con un límite inferior de -2,1084 pp, por debajo del umbral de -2 pp.
- **Reproducibilidad abierta**: no hay receta pública de ejecución en máquina limpia para el runtime `gguf-c20`; el loader TBE de GeoRefine no es compatible.
- **Nombre de archivo**: el binario canónico del Hub difiere del nombre lógico `C20.gguf` esperado por el loader nativo; si se usa este último, hay que renombrar o crear un symlink.
- **Sesgos y alucinaciones**: no disponible en la información; al tratarse de una variante abliterated/uncensored, cabe esperar menor adherencia a rechazos de seguridad y, presumiblemente, mayor riesgo de contenido sensible que en el base.
- **Contexto y cuantización**: la longitud de contexto del modelo no está publicada; IQ4_XS en expertos enrutados puede introducir degradación adicional no medida en otros benchmarks.
- **Licencia**: Apache 2.0 heredada; uso comercial permitido según la licencia, pero sin garantía de calidad del artefacto concreto ni del modelo padre uncensored.
- **Runtime**: no se puede asumir compatibilidad con llama.cpp, Ollama o LM Studio solo por la extensión GGUF; hay que validarla empíricamente antes de producción.
- **Producción**: el propio autor indica que el uso interno en producción "no cambia" el resultado de fallo de la puerta de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3.6-35B-A3B-GeoRefine-C20-GGUF
- Modelo padre intermedio: https://huggingface.co/ericpandev/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-bf16
- Revisión fijada del padre: f6ab91b5bdc2a7e7e1a1e2263c98a409509c79ed
- Revisión fijada del nombre de archivo anterior: 141f8b1ae245d31223cc5a2f438a03eb51aec256
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime GeoRefine (no compatible con C20): `pip install -U "georefine-runtime>=3.9.0"`
- Script de verificación mencionado en la card: `verify_c20.py` (incluido en el repo, según la model card)
