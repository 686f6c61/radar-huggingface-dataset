# timmyGPT/Ornith-1.5-35B-A3B-Basalt

## Resumen

Ornith-1.5-35B-A3B-Basalt es un fichero de pesos convertido por la comunidad (usuario timmyGPT) para Basalt, un motor de inferencia local orientado a GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. No se trata de un modelo entrenado desde cero ni de un lanzamiento oficial de Ornith o de Basalt, sino de un repack del checkpoint NVFP4 original de Ornith (ornith-ai/Ornith-1.5-35B-A3B-NVFP4, revisión 94e431d9), que a su vez deriva del modelo base ornith-ai/Ornith-1.5-35B-A3B. El objetivo es disponer de un único fichero autocontenido que incluya pesos, tokenizador, plantilla de chat, torre de visión y el drafter MTP del propio modelo.

La arquitectura es un transformer MoE de tipo qwen35moe, con la geometría del Qwen3.6-35B-A3B: 40 capas, tamaño oculto 2048 y 256 expertos enrutados por capa con top-8. El nombre indica 35B de parámetros totales y aproximadamente 3B activos por token, aunque el autor no publica el desglose exacto. El contexto alcanza hasta 262.144 tokens mediante el parámetro --max-context, con valor por defecto de 8.192.

Su relevancia es fundamentalmente práctica: demuestra que un modelo MoE de este tamaño puede ejecutarse íntegramente en una sola tarjeta Blackwell de 24 GB o más gracias a la cuantización NVFP4 y FP8 de los pesos, con decodificación especulativa activada por defecto mediante el drafter MTP. Es, por tanto, una pieza de infraestructura para despliegue local más que una propuesta de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen35moe), 40 capas, hidden size 2048, 256 expertos enrutados por capa con top-8 |
| Parametros totales | 35B (según denominación; desglose exacto no disponible) |
| Parametros activos | ~3B (según denominación; valor exacto no disponible) |
| Longitud de contexto | Hasta 262.144 tokens (--max-context; por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, experto compartido, cabeza de salida, drafter MTP), FP8 (proyecciones de capa) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | .basalt (fichero único autocontenido para el motor Basalt) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE): 40 capas, dimensión oculta de 2048 y 256 expertos enrutados por capa con activación top-8, más un experto compartido. La geometría coincide con la del Qwen3.6-35B-A3B, hasta el punto de que Basalt identifica los modelos por forma y reporta este fichero como Qwen3.6-35B-A3B. Incluye además una torre de visión y un drafter MTP (multi-token prediction) propio del modelo, empleado para decodificación especulativa.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; la model card del repack no los detalla y la ficha se limita a los datos proporcionados. La innovación técnica destacable en este artefacto no está en el entrenamiento sino en el empaquetado: los expertos enrutados, el experto compartido y la cabeza de salida se almacenan en NVFP4 tal cual figuraban en el checkpoint original, las proyecciones de capa en FP8, y los expertos BF16 del drafter MTP se redondean a NVFP4 en la GPU durante la carga. El resultado es un único fichero de 22,3 GB (20,7 GiB) con pesos, tokenizador, plantilla de chat, torre de visión y drafter, con SHA-256 fbb760572d8d239c59c5c7a903a386520a545b7853821f9ff9aaf6b48f2224ad.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imágenes mediante la torre de visión incluida en el fichero.
- Decodificación especulativa con el drafter MTP propio del modelo; los tokens redactados se verifican, por lo que la salida es la del propio modelo. Se puede desactivar con --spec 0.
- Salida estructurada: la model card reporta una tasa de aceptación del drafter del 74,9 % en structured output, lo que sugiere buen comportamiento en generación con formato restringido.
- Servicio mediante API compatible con OpenAI y Anthropic a través del motor Basalt.
- Razonamiento y código: no disponible en la información proporcionada (no se documentan capacidades específicas ni modo thinking).
- Tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue local en estación de trabajo con GPU Blackwell: cargar el fichero único con bin/basalt serve en una tarjeta de 24 GB o más permite servir el modelo con API compatible con OpenAI sin infraestructura en la nube, útil para entornos con requisitos de privacidad.
- Asistentes conversacionales de contexto largo: con hasta 262.144 tokens de ventana, el modelo puede mantener conversaciones o procesar documentos extensos sin truncar, ajustando --max-context según la memoria disponible.
- Procesamiento de documentos con imágenes: la torre de visión integrada permite tareas de extracción o descripción sobre capturas, diagramas o páginas escaneadas dentro del mismo fichero de despliegue.
- Generación con salida estructurada: la alta aceptación del drafter en structured output (74,9 %) lo hace adecuado para pipelines que exigen JSON u otros formatos restringidos, como extracción de datos o rellenado de formularios.
- Prototipado rápido de aplicaciones LLM: la compatibilidad con las APIs de OpenAI y Anthropic permite apuntar SDKs existentes al servidor Basalt sin reescribir el código de cliente.
- Pruebas de rendimiento y evaluación de motores: sirve como carga de trabajo representativa de un MoE de 35B en NVFP4 para medir throughput y latencia de Basalt en hardware Blackwell (por ejemplo, 291 tok/s en conversación y 11.230 tok/s de lectura de prompt de 16K en una RTX PRO 4000 Blackwell de 24 GB a 145 W).
- Investigación sobre cuantización NVFP4: al conservar los códigos y escalas originales del checkpoint, es útil para estudiar el impacto de NVFP4 en calidad y velocidad en GPUs Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye mediciones de velocidad con basalt-bench --seed 7 en una RTX PRO 4000 Blackwell (24 GB) a 145 W, con todos los pesos en la tarjeta y el drafter MTP por defecto:

| Prueba | tok/s | Aceptación del drafter |
|---|---:|---:|
| Lectura de prompt, 16K tokens | 11.230 | — |
| Decodificación, conversación | 291 | 64,5 % |
| Decodificación, salida estructurada | 371 | 74,9 % |
| Decodificación, prosa | 264 | 58,7 % |

No se ha construido una referencia BF16 para este modelo; el autor advierte de que sin el arreglo del experto compartido del PR #1334 de Basalt, la ruta de prompt escala dos veces el experto compartido NVFP4, con una KL media de aproximadamente 0,2 entre filas de prompt y filas decodificadas, frente a 0,01 con el arreglo aplicado.

## Requisitos de hardware

- VRAM: el fichero ocupa 22,3 GB (20,7 GiB) y requiere que todos los pesos estén en la tarjeta; se necesita una GPU Blackwell (sm_120) de 24 GB o más. Los modos multi-GPU se rechazan para este modelo.
- GPU recomendadas: RTX PRO 4000 Blackwell (24 GB) es la tarjeta de referencia en las mediciones; cualquier Blackwell de 24 GB o más debería ser válida. No se documenta compatibilidad con A100, H100 ni RTX 4090, y sm_120 excluye arquitecturas anteriores.
- GPU de consumo: cabe en tarjetas Blackwell de 24 GB; no se indica soporte para GPUs de consumo de generaciones previas.
- Caché KV: puede reducirse con --kv int8 o --kv nvfp4 para aliviar la presión de memoria con contextos largos.
- Despliegue: motor Basalt (bin/basalt serve), con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato .basalt.
- Latencia y throughput: según las mediciones del autor, 291 tok/s en decodificación de conversación, 371 tok/s en salida estructurada, 264 tok/s en prosa y 11.230 tok/s de lectura de prompt de 16K tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a lo documentado:

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Basalt | 35B totales, ~3B activos | 262.144 | MIT | .basalt, motor Basalt en Blackwell |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales, ~3B activos | no disponible | MIT | pesos originales; motor no disponible |
| ornith-ai/Ornith-1.5-35B-A3B-NVFP4 | 35B totales, ~3B activos | no disponible | MIT | checkpoint NVFP4 original |
| Qwen3.6-35B-A3B | 35B totales, ~3B activos (misma geometría) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un lanzamiento oficial de Ornith ni de Basalt; es una conversión de la comunidad sin descargas ni valoraciones en el momento de la ficha.
- Requiere una compilación de Basalt que incluya el arreglo del experto compartido del PR #1334; sin él, la calidad se degrada de forma medible (KL media de ~0,2 frente a 0,01).
- No existe referencia BF16 para validar la calidad de la conversión; las evaluaciones de fidelidad respecto al modelo original no están disponibles.
- Solo funciona en GPUs NVIDIA Blackwell (sm_120) de 24 GB o más y rechaza modos multi-GPU, lo que limita el hardware utilizable.
- El formato .basalt es específico del motor Basalt; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- El contexto máximo de 262.144 tokens exige reducir la caché KV (--kv int8 o --kv nvfp4) y puede no ser alcanzable con 24 GB según la carga.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe; deben evaluarse empíricamente antes de usarlo en producción.
- La licencia MIT permite uso comercial, pero al ser un repack conviene verificar la licencia del modelo base y del checkpoint original.
- Basalt identifica el modelo por forma y lo reporta como Qwen3.6-35B-A3B, lo que puede confundir en registros y herramientas de gestión.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/timmyGPT/Ornith-1.5-35B-A3B-Basalt
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Checkpoint NVFP4 original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-NVFP4
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/LICENSE
- Motor Basalt: https://github.com/jesdga95/basalt
- PR del arreglo del experto compartido: https://github.com/jesdga95/basalt/pull/1334
