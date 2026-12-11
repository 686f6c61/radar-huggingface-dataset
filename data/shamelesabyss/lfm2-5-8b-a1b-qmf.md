# ShamelesAbyss/LFM2.5-8B-A1B-QMF

## Resumen

LFM2.5-8B-A1B-QMF es un paquete de artefactos comprimidos en formato propietario Quantum Morph Format (QMF v1), derivado del modelo LiquidAI/LFM2.5-8B-A1B en el commit fijado dd83f5cb02aa2938b66bba9a9998d38d0517c1f3. Lo desarrolla ShamelesAbyss (Quantum Morph Laboratory, version 0.9.0, nombre en clave PROJECT CHIMERA) y no constituye un modelo nuevo ni un ajuste fino, sino una redistribucion cuantizada de los pesos del modelo base en contenedores QMF que requieren el runtime nativo de QML (escrito en Rust seguro) para cargarse. No es un checkpoint compatible con Transformers ni con GGUF.

El modelo subyacente es un transformer MoE disperso de la familia lfm2_moe: 24 capas totales (2 densas y 22 MoE), 32 expertos por capa con enrutamiento sigmoide top-4, convolucion causal corta combinada con atencion GQA y q_layernorm/k_layernorm. Tiene 8.467.856.832 parametros totales y 1.685.666.496 parametros activos por token, lo que lo situa en la categoria de modelos MoE de ~8B con ~1,7B activos, disenados para inferencia eficiente en hardware de consumo.

La relevancia de este repositorio es fundamentalmente metodologica: documenta una comparativa controlada de tecnicas de cuantizacion extrema (INT3 con GPTQ calibrado con BOS y Hadamard, y QMR-225 de precision mixta ponderada por comportamiento) sobre un MoE, incluyendo el punto de colapso sub-2-bit (qmr-175-v2, retenido por fallo catastrofico con PPL 35,592x). Es material de investigacion reproducible, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2_moe (transformer MoE disperso con conv causal corta + GQA) |
| Parametros totales | 8.467.856.832 |
| Parametros activos | 1.685.666.496 por token (top-4 de 32 expertos) |
| Longitud de contexto | 8192 tokens (segun benchmarks del autor) |
| Tipos de cuantizacion | INT3 + GPTQ con Hadamard calibrado en BOS (int3_hadamard.qmf); QMR-225 de precision mixta (int4_sym_group, int3_asym_group, int2_asym_group, ternary_packed, echo_corrected, dense_bf16, dense_f32) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | QMF v1 (Quantum Morph Format, contenedor nativo propietario); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura lfm2_moe: 24 capas en total, de las cuales 2 son densas y 22 son capas MoE con 32 expertos cada una y enrutamiento sigmoide top-4. Combina una convolucion causal corta con atencion de consultas agrupadas (GQA) y normalizacion q_layernorm/k_layernorm. Con 8,47B parametros totales y 1,69B activos por token, el coste computacional por token es comparable al de un modelo denso de ~1,7B, mientras que la capacidad representacional se aproxima a la de un 8B.

Este repositorio no aporta entrenamiento nuevo: redistribuye los pesos del modelo base tras compresion. La innovacion tecnica esta en el pipeline de cuantizacion de QML v0.9.0, implementado en Rust seguro (con prohibicion explicita de codigo unsafe y sin runtime de Python). Se aplican dos estrategias: (1) INT3 convencional con GPTQ calibrado con el token BOS y rotacion de Hadamard, y (2) QMR-225, una asignacion de precision mixta ponderada por comportamiento que combina grupos simetricos int4, asimetricos int3 e int2, empaquetado ternario y tensores densos en bf16/f32. Sobre 2.302 tensores, la mezcla QMR-225 queda un 30,8% por debajo de INT3 y 7,1x por debajo de BF16. El autor documenta tambien un limite de colapso: por debajo de 2 bits (qmr-175-v2, 1,750 bpp) el MoE degrada de forma catastrofica (PPL 35,592x, generacion repetitiva tipo " a a a..."), por lo que ese artefacto se retiene.

## Capacidades

- Generacion de texto y conversacion multi-turno, condicionada al uso obligatorio de ChatML y del token BOS `<|startoftext|>`.
- Razonamiento con cadenas de pensamiento: el autor advierte que los checkpoints comprimidos pueden emitir cadenas verbose con etiquetas think.
- Capacidad de codigo, matematicas y conocimiento general heredada del modelo base LiquidAI, aunque degradada por la cuantizacion (7/12 en titan-suite-v1 frente a 11/12 del BF16 de referencia).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no verificado en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: si, con advertencia de verbosidad excesiva en los artefactos comprimidos.

## Casos de uso

- Investigacion en cuantizacion extrema de MoE: el repositorio sirve como caso de estudio reproducible de INT3 con Hadamard frente a precision mixta QMR-225 sobre un MoE de 8B, con metricas de PPL, top-1 y tasa de acierto de cache de expertos en GPU.
- Evaluacion de limites de compresion: permite reproducir el punto de colapso sub-2-bit documentado (qmr-175-v2) y validar metodologias de proteccion de capas sensibles en arquitecturas con enrutamiento disperso.
- Inferencia en GPU de consumo con presupuesto de VRAM ajustado: el artefacto qmr-225.qmf ocupa 2.381.578.294 bytes (2,250 bpp) y mantiene 1.920,5 MiB residentes en cache de expertos, lo que permite ejecutarlo en una RTX 4070 de 7,76 GiB con kv en int8 y contexto de 8192.
- Pruebas de rendimiento de runtimes nativos: util para comparar el runtime QML en Rust con alternativas como llama.cpp o vLLM en escenarios de MoE cuantizado, midiendo tok/s y latencia de carga en frio (8,17 s documentados).
- Despliegue de prototipos conversacionales de bajo coste: con ChatML y BOS correctos, el modelo puede gestionar dialogos multi-turno, aunque con calidad reducida frente al BF16 y riesgo de bucles de 3 gramos en tareas de recall abierto.
- Validacion de integridad y recuperacion de artefactos: el bundle incluye SHA256SUMS.txt, ATTRIBUTION.md y RECOVERY_GENESIS.md, lo que lo hace util para auditar procedencia y verificabilidad de pesos comprimidos en entornos de investigacion.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en RTX 4070 con 7,76 GiB de VRAM, backend WGPU Hybrid, kv en int8 y contexto de 8192. La referencia de PPL es 69,33.

| Artefacto | Metodo | Tamano (bytes) | BPP | titan-suite-v1 | Bucles | Decodificacion media | Ratio PPL | Top-1 | Cache de expertos GPU |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 de referencia | Sin comprimir | 16.936.552.864 | 16,001 | 11/12 (91,7%) | 0 | 0,75 tok/s | 1,000x | 100,0% | 65,79% (5.108,7 MiB, thrashing) |
| int3_hadamard.qmf | INT3 + GPTQ BOS | 3.443.965.550 | 3,254 | 7/12 (58,3%) | 2 | 6,47 tok/s | 1,031x (71,50) | 54,4% | 99,74% (2.998,8 MiB) |
| qmr-225.qmf | QMR-225 + GPTQ BOS | 2.381.578.294 | 2,250 | 7/12 (58,3%) | 1 | 5,21 tok/s | 1,692x (117,28) | 52,6% | 99,77% (1.920,5 MiB) |
| qmr-175-v2.qmf (retenido) | QMR sub-2-bit | 1.852.256.772 | 1,750 | no disponible | no disponible | 2,41 tok/s | 35,592x (2.467,52) | 15,8% | retenido (fallo catastrofico) |

Validacion adicional de QMR-225 en chimera-suite-v1 (n=12): 5/12 (41,7%), 3 bucles de repeticion, 5,17 tok/s de decodificacion media, 8,17 s de carga en frio, 99,77% de acierto de cache de expertos, presupuesto 1.920,5 MiB / 5.898,2 MiB y colocacion de 89 operadores en GPU y 0 en CPU.

## Requisitos de hardware

- VRAM para inferencia: el artefacto qmr-225.qmf requiere aproximadamente 1.920,5 MiB residentes en cache de expertos y opera dentro de un presupuesto de 5.898,2 MiB; el int3_hadamard.qmf necesita unos 2.998,8 MiB residentes.
- GPU recomendadas: RTX 4070 (7,76 GiB) es la plataforma de validacion documentada; GPU con 8 GiB o mas son suficientes para los artefactos comprimidos.
- Cabe en GPU de consumo: si, en RTX 4070 y previsiblemente en modelos con 8 GiB o mas. No hay datos para GPUs de gama baja.
- Opciones de despliegue: exclusivamente el runtime nativo Quantum Morph Laboratory v0.9.0 o superior (comandos qml benchmark, qml run, Q-Synapse). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,47 tok/s con int3_hadamard y 5,21 tok/s con qmr-225 en RTX 4070, frente a 0,75 tok/s del BF16 de referencia. Carga en frio de 8,17 s para qmr-225.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-QMF (este) | 8,47B / 1,69B | 8192 | LFM Open License v1.0 | QMF v1 (runtime QML) | Hugging Face, 41 descargas |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,47B / 1,69B | no disponible | LFM Open License v1.0 | safetensors | Hugging Face |
| BF16 de referencia del autor | 8,47B / 1,69B | 8192 | LFM Open License v1.0 | BF16 sin comprimir | Incluido como referencia de benchmark |

No se dispone de datos de benchmarks de terceros ni de comparativas con otros MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo ni un ajuste fino: es una redistribucion cuantizada de pesos del modelo base. Cualquier evaluacion de capacidades debe atribuirse al modelo LiquidAI original.
- No es compatible con Transformers, GGUF, vLLM, llama.cpp ni Ollama. Requiere el runtime QML v0.9.0 o superior, lo que limita su portabilidad y su uso en infraestructuras estandar.
- Calidad degradada: en titan-suite-v1 pasa de 11/12 (BF16) a 7/12 (ambos artefactos comprimidos), con top-1 de 54,4% y 52,6% frente al 100% de referencia.
- Ratio de perplejidad elevado en QMR-225: 1,692x frente a 1,031x de INT3, con PPL absoluta de 117,28 frente a 71,50.
- Riesgo de bucles de repeticion de 3 gramos en tareas de recall abierto y cadenas de razonamiento verbose; el autor lo documenta explicitamente.
- El artefacto sub-2-bit (qmr-175-v2) presenta fallo catastrofico y esta retenido; no debe usarse como referencia de viabilidad de cuantizacion por debajo de 2 bits.
- Evaluacion limitada a decodificacion greedy determinista (temperature=0,0, max_tokens=256); no hay datos sobre muestreo estocastico, contextos largos mas alla de 8192 ni cargas concurrentes.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Licencia LFM Open License v1.0: es necesario revisar los terminos del archivo LICENSE para uso comercial; el autor la califica como "other" y no se detallan restricciones adicionales en la informacion disponible.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada, aunque la degradacion por cuantizacion y los bucles de repeticion sugieren mayor propension a errores que el BF16 de referencia.
- El repositorio incluye contenido conmemorativo ajeno a la ficha tecnica; no afecta a las especificaciones pero conviene tenerlo en cuenta al citar la fuente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShamelesAbyss/LFM2.5-8B-A1B-QMF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Commit del modelo base: dd83f5cb02aa2938b66bba9a9998d38d0517c1f3
- Quantum Morph Laboratory v0.9.0 (PROJECT CHIMERA): https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases/tag/v0.9.0
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
