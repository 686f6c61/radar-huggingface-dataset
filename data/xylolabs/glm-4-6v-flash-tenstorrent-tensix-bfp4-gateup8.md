# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8 es una cuantización y reempaquetado de los pesos del decodificador de texto del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el runtime tensix-runner y la pila tt-metal/ttnn. El repositorio no contiene un modelo nuevo: contiene los pesos del decodificador de texto y la LM head en formato de bloques de punto flotante (bfloat4_b y bfloat8_b) empaquetados en tiles propios de Tensix, omitiendo el codificador de visión del modelo original.

La relevancia de esta ficha es acotada pero específica: permite ejecutar la rama de texto de un modelo de la familia GLM-4.6V sobre hardware no-GPU de Tenstorrent con cuantización de 4 y 8 bits por bloques, con métricas de fidelidad frente al modelo en bf16 (KL medio de 0,02167 y 92,8 % de coincidencia top-1 sobre 16.256 posiciones en inglés y coreano) y benchmarks medidos en una única chip Blackhole p300c. El repositorio ocupa 9,4 GB y declara licencia MIT heredada del modelo base.

Al tratarse de un artefacto de cuantización orientado a un runtime concreto, no es un sustituto directo del modelo original en Transformers: para usar en Hugging Face Transformers hay que desempaquetar a bf16 con la herramienta tensix_bfp.packed unpack del repositorio tensix-bfp-gptq.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto transformer del modelo base GLM-4.6V-Flash (el codificador de visión se omite en este repositorio); pesos empaquetados en tiles Tensix |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada (el benchmark mide decodificación con posición d4096, lo que indica soporte de al menos 4.096 tokens en la ruta de texto) |
| Tipos de cuantizacion | Block floating point: bfloat4_b en attention y MLP down (bfloat8_b en capas 0-2), bfloat8_b en MLP gate/up, bf16 en el resto |
| Idiomas soportados | Chino (zh) e inglés (en) según la model card; las métricas de fidelidad incluyen además coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (bfp4-mix-packed/); desempaquetables a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo subyacente, zai-org/GLM-4.6V-Flash, es un modelo multimodal de tipo imagen-texto a texto. Esta publicación de Xylolabs no entrena ni ajusta el modelo: cuantiza y reempaqueta únicamente los pesos del decodificador de texto y de la LM head, dejando fuera el codificador de visión. La cuantización emplea bloques de punto flotante (block floating point) con precisión mixta: bfloat4_b en las proyecciones de atención y en la proyección down del MLP, bfloat8_b en las capas 0-2 de esas mismas matrices y en las proyecciones gate/up del MLP, y bf16 en el resto de tensores. Los pesos se almacenan en el diseño de tiles que espera el hardware Tensix.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Tampoco se detalla en esta model card si el modelo base emplea mezcla de expertos, atención lineal u otras innovaciones; lo único documentado aquí es el esquema de cuantización y el formato de empaquetado para el runtime tensix-runner (commit fc5416c o posterior), con herramientas de desempaquetado en el repositorio tensix-bfp-gptq.

## Capacidades

- Generación de texto en la ruta de texto del modelo base GLM-4.6V-Flash, con paridad greedy 32/32 frente a la referencia en el benchmark de texto declarado por el autor.
- Capacidad multimodal del modelo base (entrada de imagen y texto): el codificador de visión no está incluido en este repositorio, por lo que esta publicación cubre solo el camino de texto salvo que se combine con los pesos de visión del modelo original.
- Soporte multilingüe limitado a chino e inglés según la model card; las pruebas de fidelidad de la cuantización incluyen coreano.
- Ejecución sobre aceleradores Tenstorrent Tensix mediante tensix-runner y la pila tt-metal/ttnn/tt-forge.
- Desempaquetado a bf16 para su uso en Hugging Face Transformers con la utilidad tensix_bfp.packed unpack.
- Soporte de tool calling, function calling, modo de razonamiento o agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: despliegue del decodificador de GLM-4.6V-Flash en una chip Blackhole p300c o en plataformas Wormhole usando tensix-runner, aprovechando el empaquetado en tiles y la cuantización BFP4/BFP8 para reducir el espacio de pesos a 9,43 GB.
- Evaluación de cuantización en producción: uso del par de métricas KL medio (0,02167) y coincidencia top-1 (92,8 %) sobre WikiText-2 y Wikipedia en coreano para decidir si la pérdida de fidelidad es aceptable antes de sustituir una ejecución bf16.
- Investigación en eficiencia energética: el benchmark reporta 50,0 W y 3,931 J/token en decodificación con batch 1, útil para estudios comparativos de coste energético por token en aceleradores no-GPU.
- Prototipado de asistentes conversacionales en inglés y chino sobre equipos TT-QuietBox 2, con un throughput de generación de 11,57 tok/s a d0 y 11,58 tok/s a d4096.
- Pipeline de prellenado de prompts largos: con 3.934 tok/s en pp512, el modelo es adecuado para escenarios donde el coste dominante es el procesado del prompt y la generación es corta.
- Integración en flujos de Transformers: desempaquetando bfp4-mix-packed a bf16 se puede cargar el decodificador en Transformers para tareas de análisis offline o para comparar salidas frente a la versión cuantizada en Tensix.
- Referencia para desarrolladores de kernels: el repositorio sirve como ejemplo reproducible de cuantización block floating point con precisión mixta por capa (bfloat8_b en capas 0-2) aplicada a un decodificador multimodal.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente al modelo en bf16 (KL sobre 16.256 posiciones en inglés y coreano; WikiText-2 y Wikipedia en coreano):

| Carpeta | Precisión | Tamaño (GB) | KL medio | Top-1 (%) |
|---|---|---:|---:|---:|
| bfp4-mix-packed/ | Attention y MLP down en bfloat4_b (bfloat8_b en capas 0-2); MLP gate/up en bfloat8_b; resto bf16 | 9,430 | 0,02167 | 92,8 |

Rendimiento en una chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación eager, ttnn 0.83.0, paridad greedy 32/32 en la ruta de texto):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| bfp4-mix-packed/ | 1 | 3.934 | 11,57 | 11,58 | 50,0 | 3,931 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este artefacto cuantizado.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c y plataformas Wormhole según las etiquetas del repositorio). No está pensado para GPU NVIDIA ni AMD en su formato empaquetado.
- Tamaño en disco: 9,4 GB para el repositorio completo; la carpeta bfp4-mix-packed ocupa 9,430 GB.
- VRAM en GPU: no aplica al formato empaquetado; tras desempaquetar a bf16 el requisito de memoria sería el del decodificador de texto de GLM-4.6V-Flash, dato no disponible en la información proporcionada.
- GPU de consumo: no disponible; este artefacto no está orientado a GPU de consumo.
- Despliegue: tensix-runner (commit fc5416c o posterior) sobre tt-metal/ttnn 0.83.0; para Transformers, desempaquetado previo con python -m tensix_bfp.packed unpack desde tensix-bfp-gptq.
- Rendimiento medido: 3.934 tok/s en prellenado pp512 y 11,57 tok/s en generación tg128 con batch 1 en una Blackhole p300c, con 50,0 W de consumo y 3,931 J/token.
- Latencia: no disponible de forma explícita; a 11,57 tok/s la latencia por token es de aproximadamente 86 ms en las condiciones del benchmark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8 | No disponible | No disponible (≥4.096 tokens medidos en benchmark) | KL 0,02167 y top-1 92,8 % frente a bf16; 11,57 tok/s en Blackhole p300c | MIT | Hugging Face, 92 descargas |
| zai-org/GLM-4.6V-Flash (modelo base) | No disponible | No disponible | Referencia bf16 del artefacto cuantizado | No disponible en la información proporcionada | Hugging Face |
| Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix (versión sin sufijo BFP4-GateUp8 referenciada en la model card) | No disponible | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (modelos multimodales cuantizados para aceleradores Tenstorrent) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio omite el codificador de visión: no es un modelo imagen-texto completo por sí mismo, pese a la etiqueta image-text-to-text del pipeline.
- Los pesos están empaquetados en tiles Tensix y requieren tensix-runner o un desempaquetado previo a bf16; no se cargan directamente en Transformers sin ese paso.
- La cuantización introduce pérdida de fidelidad medible: KL medio de 0,02167 y 92,8 % de coincidencia top-1, lo que implica que aproximadamente un 7 % de las decisiones greedy difieren del modelo en bf16.
- El benchmark de rendimiento se limita a una única chip Blackhole p300c, batch 1 y decodificación eager; no hay datos de escalado multi-chip ni de batch mayor.
- Idiomas declarados: solo chino e inglés. El rendimiento en otros idiomas, incluido el castellano, no está evaluado.
- Riesgo de alucinación: no evaluado en la información proporcionada; debe asumirse el del modelo base.
- Licencia MIT heredada del modelo base; el autor indica que los cambios están listados en NOTICE y que se debe citar a zai-org/GLM-4.6V-Flash. Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- El repositorio tiene 92 descargas y 0 likes, por lo que la validación comunitaria es muy limitada.
- Los datos de parámetros totales y longitud de contexto del modelo base no están disponibles en la información proporcionada y no deben inferirse del tamaño del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización y desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks (BENCHMARKS.md, referenciado en la model card): https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8/blob/main/BENCHMARKS.md
