# SuperLogic/Qwen4-35B-A3B-abliterated-Dflash2-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-Dflash2-GGUF es un empaquetado de integración de motor, no un modelo nuevo. SuperLogic toma los pesos abliterated de Qwen4-35B-A3B publicados por SC117 (cuantización GSQ-RCO IQ3_XXS) y los reempaqueta en el formato trunk-40 que carga el motor Strata/Flash2, añadiendo un cabezal de decodificación especulativa DFlash2. El objetivo declarado es demostrar que la aceleración es agnóstica al modelo: el mismo pipeline que sirve a otras variantes puede servir un build abliterated sin modificar los pesos.

El modelo subyacente es un transformer de mezcla de expertos (MoE) de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del identificador. La contribución técnica del repositorio es el empaquetado para decodificación especulativa con un drafter de copia de 24 gramos y una ventana WIN 16, orientado a ejecución en GPU de portátil con 8 GB de VRAM y contexto de 262.000 tokens.

Es relevante por dos motivos: por un lado, muestra una vía de despliegue de modelos MoE grandes en hardware de consumo mediante cuantización agresiva (IQ3_XXS) y decodificación especulativa; por otro, el modelo está abliterated, es decir, con la alineación de seguridad sustancialmente reducida, lo que lo hace inadecuado para producción general y lo restringe a investigación de seguridad, interpretabilidad y red teaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), empaquetado trunk-40 para motor Strata/Flash2 |
| Parametros totales | 35B (según identificador del modelo) |
| Parametros activos | 3B (según identificador del modelo) |
| Longitud de contexto | 262.000 tokens (habilitado en el motor; longitud entrenada del build base) |
| Tipos de cuantizacion | IQ3_XXS (pesos principales), IQ4_NL (tabla PLE / n-gram), q4_0 (cabezal drafter DFlash2), BF16 (proyector de visión) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (trunk-40), packs propietarios del motor (.pack, .bin), mmproj BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Qwen con 35B parámetros totales y 3B activos, del que no se proporcionan detalles de composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO. La variante abliterated de SC117 reduce la alineación de seguridad mediante técnicas de abliteration sobre los pesos originales, y la cuantización GSQ-RCO IQ3_XXS procede de ISTA-DASLab.

La innovación del repositorio es la integración de decodificación especulativa DFlash2: un cabezal drafter cuantizado a q4_0 con selección de 4 candidatos, un perfil de enrutamiento de expertos (40x256) para la caché por capa, y un drafter de copia de 24 gramos con ventana WIN 16. El motor usa caché K/V en fp16 con 4096 celdas residentes y rellena una caché de expertos de aproximadamente 3 GiB de VRAM en el primer arranque. No se modifican los pesos del modelo: solo se reempaquetan en el layout trunk-40 que el motor lee de forma nativa.

## Capacidades

- Generación de texto y razonamiento (el tag `reasoning` indica soporte de modo de razonamiento, con etiquetas think en la model card).
- Generación y edición de código, con un rendimiento declarado especialmente alto en ediciones por copia-pega (~200 tok/s).
- Capacidades multimodales: el repositorio incluye `mmproj-BF16.gguf`, proyector de visión heredado del modelo base.
- Conversación multi-turno con contexto largo de hasta 262.000 tokens.
- Idiomas: inglés y chino; no se declara soporte de castellano.
- Sin mención de tool calling ni function calling en la información disponible.
- Sin mención de soporte de agentes o razonamiento multi-paso más allá del modo de razonamiento.
- Comportamiento abliterated: responde a solicitudes que el modelo original rechazaría.

## Casos de uso

- Investigación de interpretabilidad: estudiar qué circuitos internos cambian tras la abliteration comparando este build con el Qwen4-35B-A3B original, gracias a que los pesos son idénticos al build de SC117 y solo cambia el empaquetado.
- Red teaming y evaluación de robustez: generar ataques y respuestas dañinas en entorno controlado para entrenar clasificadores de seguridad, usando la alta velocidad de decodificación (~110 tok/s en chat) para producir grandes volúmenes de muestras.
- Estudio de mecanismos de rechazo: analizar las diferencias de activación entre el modelo alineado y el abliterated en tareas de refusal, aprovechando el contexto de 262K para prompts de análisis largos.
- Pruebas de decodificación especulativa: validar el rendimiento del drafter DFlash2 sobre un modelo MoE de 35B en una GPU de 8 GB, midiendo la tasa de aceptación del drafter de copia de 24 gramos.
- Procesamiento de documentos largos en inglés o chino: resumen y extracción sobre corpus de hasta 262K tokens en una GPU de consumo, con la caché de expertos ya caliente.
- Demostración de despliegue en hardware limitado: servir un MoE de 35B en un portátil con RTX 4060 de 8 GB mediante el motor Strata/Flash2, como referencia para integraciones de aceleración agnósticas al modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos numéricos son de velocidad del motor, medidos en una RTX 4060 Laptop (8 GB, sm_89):

| Métrica | Valor |
|---|---|
| Chat / prosa | ~110 tok/s |
| Ediciones de código (copia-pega) | ~200 tok/s |
| Contexto habilitado | 262K tokens |
| VRAM de caché de expertos | ~3 GiB (tras el primer arranque) |

El autor advierte que estas cifras son el envelope del motor y que este build se verificó a nivel de aplicación (las tres rutas de API responden correctamente), no re-benchmarkeado por cuantización.

## Requisitos de hardware

- VRAM: 8 GB o más en GPU NVIDIA (probado en sm_89); la caché de expertos ocupa ~3 GiB adicionales tras el primer arranque, que tarda unos minutos.
- GPU recomendadas: RTX 4060 Laptop (probada), cualquier NVIDIA con sm_89 o superior y al menos 8 GB; no se documentan pruebas en A100, H100 ni RTX 4090.
- RAM: 32 GB recomendados.
- Disco: ~30 GB.
- Sistema: Windows 10/11 o Linux, Python 3.12 o superior.
- Despliegue: exclusivamente mediante el motor Strata/Flash2 (`strata.exe`, `strata-vision.exe` y DLLs CUDA en `bin/`), lanzando `terminal/serve/server.py` con el config `llmserver-abliterated.json` en el puerto 18080. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~110 tok/s en chat y ~200 tok/s en ediciones de código según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este build (SuperLogic) | 35B totales / 3B activos | 262K | Apache 2.0 | GGUF trunk-40 + packs | Abliterated, motor propietario, 8 GB VRAM |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B / 3B | no disponible | Apache 2.0 | GGUF | Mismos pesos, sin integración DFlash2 |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | Apache 2.0 | safetensors (presumiblemente) | Modelo original alineado |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | no disponible | Apache 2.0 | GGUF | Cuantización GSQ-RCO del original |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la alineación de seguridad está sustancialmente reducida y cumplirá muchas solicitudes dañinas, poco éticas, ofensivas o ilegales que el Qwen4-35B-A3B original rechazaría.
- Uso declarado exclusivamente para investigación legítima: interpretabilidad, seguridad de IA, estudio de mecanismos de rechazo, red teaming y evaluación de robustez.
- Requiere capas propias de seguridad, moderación y prevención de abuso antes de cualquier despliegue.
- Solo inglés y chino; sin soporte declarado de castellano.
- Dependencia total del motor Strata/Flash2: sin compatibilidad documentada con ecosistemas estándar como llama.cpp u Ollama, lo que limita la portabilidad.
- El primer arranque tarda varios minutos y consume ~3 GiB de VRAM adicionales para llenar la caché de expertos.
- Sin benchmarks de calidad publicados; las cifras de velocidad son del envelope del motor y no re-verificadas por cuantización.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso debe cumplir la legislación aplicable; los subidores declinan toda responsabilidad por mal uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SuperLogic/Qwen4-35B-A3B-abliterated-Dflash2-GGUF
- Modelo base abliterated (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
