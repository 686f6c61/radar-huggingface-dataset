# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen/Qwen2.5-7B-Instruct-1M, publicada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion de pesos del modelo base de Qwen con cuantizacion en bloque de punto flotante (block floating point, BFP) aplicada de forma selectiva: las capas MLP en bfloat4_b, las capas de atencion en bfloat8_b y el resto de tensores en bf16. El objetivo es reducir el espacio ocupado y el coste de inferencia en hardware Tensix manteniendo una divergencia controlada respecto al modelo original en bf16.

El modelo base, Qwen2.5-7B-Instruct-1M, es un transformer denso de aproximadamente 7.600 millones de parametros con una ventana de contexto extendida a 1 millon de tokens, desarrollado por el equipo Qwen de Alibaba. Esta version cuantizada hereda esas capacidades de generacion de texto, razonamiento, codigo y conversacion multi-turno, pero con pesos adaptados al formato de tiles de Tensix (ttnn), lo que permite cargarlos directamente en dispositivos Tenstorrent mediante ttnn y tt-metal.

La relevancia de esta ficha radica en que documenta un caso poco comun: una cuantizacion de 4 bits en bloque pensada para aceleradores de inferencia no convencionales (NPU Tensix) en lugar de GPU. El repositorio incluye cuatro carpetas (bfp4, bfp4-packed, bfp8, bfp8-packed), con tamanos empaquetados de 6,262 GB y 9,114 GB respectivamente, y con valores de divergencia KL respecto a bf16 de 0,03451 (BFP4) y 0,00154 (BFP8) sobre 16.184 posiciones de texto en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), cuantizacion block floating point selectiva para Tensix |
| Parametros totales | 7.615.616.512 (7,62 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base Qwen2.5-7B-Instruct-1M) |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); carpetas bfp4, bfp4-packed, bfp8, bfp8-packed |
| Idiomas soportados | en (segun model card); el modelo base soporta multilingue, pero la cuantizacion declara solo ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas sin empaquetar) y tiles Tensix empaquetados (carpetas *-packed) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct-1M: un transformer decoder-only denso con atencion por ventanas y mecanismos de extrapolacion de contexto para alcanzar 1 millon de tokens. Xylolabs no entrena el modelo; aplica una cuantizacion post-entrenamiento basada en block floating point (BFP) con un esquema de GPTQ, segun el repositorio tensix-bfp-gptq. La cuantizacion es asimetrica por capas: las proyecciones MLP (gate, up, down) se almacenan en bfloat4_b, las proyecciones de atencion (q, k, v, o) en bfloat8_b, y el resto de tensores (embeddings, normas, cabezas) permanecen en bf16.

La innovacion tecnica principal es el empaquetado en tiles Tensix: las carpetas bfp4-packed y bfp8-packed contienen los mismos valores que sus equivalentes sin empaquetar, pero almacenados como bytes de tile Tensix, lo que permite cargarlos con tensix-runner (commit 1cd8d64 o posterior) sin conversion adicional. Los scripts pack_tensix.py y verify_grid.py, incluidos en el repositorio, permiten empaquetar y verificar la equivalencia tensor a tensor; la unica diferencia documentada es el signo del cero (-0.0 se carga como +0.0). No se dispone de informacion sobre el dataset de calibracion usado para la cuantizacion, ni sobre procesos de RLHF o DPO adicionales en esta version.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen2.5-7B-Instruct-1M.
- Razonamiento y matematicas de nivel medio, segun las capacidades del modelo base.
- Generacion de codigo y soporte de instrucciones tecnicas.
- Ventana de contexto de hasta 1 millon de tokens, adecuada para documentos largos y analisis de repositorios completos.
- Soporte de tool calling y function calling, heredado de Qwen2.5-Instruct.
- Capacidad de agentes y razonamiento multi-paso, segun el modelo base.
- Capacidades multilingues del modelo base, aunque la model card de esta cuantizacion declara solo ingles.
- Modo de pensamiento (thinking) no documentado en esta cuantizacion; el modelo base no lo expone como etiquetas think en su model card principal.
- Inferencia optimizada para NPU Tensix mediante ttnn y tt-metal.

## Casos de uso

- Analisis de documentos extensos en ingles: el modelo puede procesar contratos, informes o articulos de hasta 1 millon de tokens en una sola pasada, lo que permite resumir o extraer entidades sin fragmentacion. Es adecuado porque hereda la ventana de contexto extendida del modelo base.
- Despliegue en hardware Tenstorrent: equipos con NPU Tensix pueden cargar las carpetas bfp4-packed o bfp8-packed directamente con tensix-runner, reduciendo el espacio en DRAM a 6,26 GB o 9,11 GB respectivamente frente a los aproximadamente 15 GB en bf16.
- Generacion de codigo en pipelines internos: con soporte de tool calling, el modelo puede integrarse en flujos de CI/CD para autocompletar funciones, generar tests o revisar parches, siempre que el entorno de ejecucion sea Tensix o se use la version sin empaquetar en transformers.
- Atencion al cliente automatizada en ingles: conversaciones multi-turno con contexto largo permiten recordar el historial completo de un cliente sin truncamiento, lo que mejora la coherencia de las respuestas.
- Investigacion sobre cuantizacion BFP: el repositorio incluye metricas de divergencia KL y scripts de verificacion, lo que lo convierte en un banco de pruebas para estudiar el impacto de bfloat4_b y bfloat8_b en la calidad de un transformer de 7B.
- Prototipado en entornos con restricciones de memoria: la version bfp4 sin empaquetar (6,26 GB) puede cargarse en transformers con dtype bfloat16 y device_map auto, lo que permite probar el modelo en una GPU consumer de 8-12 GB con cuantizacion adicional o en CPU con suficiente RAM.
- Evaluacion comparativa de formatos: las cuatro carpetas permiten medir el equilibrio entre tamano (6,26 GB frente a 9,11 GB) y fidelidad (KL 0,03451 frente a 0,00154) para decidir que formato usar en produccion.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de divergencia KL respecto al modelo en bf16, calculadas sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Formato | Tamano empaquetado (GB) | KL media respecto a BF16 |
|---|---|---|
| bfp4 / bfp4-packed | 6,262 / 6,269 | 0,03451 |
| bfp8 / bfp8-packed | 9,114 / 9,121 | 0,00154 |

No se dispone de datos de latencia ni throughput en NPU Tensix en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 6,3 GB para bfp4 y 9,1 GB para bfp8 en formato empaquetado; en formato sin empaquetar, el espacio en disco es similar, pero la carga en transformers puede requerir mas memoria temporal durante la conversion.
- GPU recomendadas: no aplica de forma nativa; el modelo esta optimizado para NPU Tensix de Tenstorrent. Para uso en GPU, la carpeta bfp4 sin empaquetar puede cargarse con transformers en bfloat16, lo que requiere aproximadamente 15 GB de VRAM (equivalente a un modelo de 7B en bf16).
- Cabe en GPU consumer: la version bfp4 sin empaquetar en bf16 requiere unos 15 GB, por lo que cabe en RTX 4090 (24 GB) y en RTX 4080 (16 GB) con margen ajustado; en GPUs de 8-12 GB seria necesario aplicar una cuantizacion adicional (por ejemplo, GPTQ o AWQ) no incluida en este repositorio.
- Opciones de despliegue: tensix-runner (commit 1cd8d64 o posterior) para las carpetas empaquetadas; transformers con AutoModelForCausalLM para las carpetas sin empaquetar; ttnn y tt-metal para integracion directa en Tensix.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP | 7,62 mil millones | 1M | BFP4/BFP8 selectiva | Apache 2.0 | NPU Tensix |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7,62 mil millones | 1M | bf16 | Apache 2.0 | GPU/CPU |
| Qwen/Qwen2.5-7B-Instruct (sin 1M) | 7,62 mil millones | 32K (tipico) | bf16 | Apache 2.0 | GPU/CPU |
| Meta/Llama-3.1-8B-Instruct | 8,03 mil millones | 128K | bf16 | Llama 3.1 Community | GPU/CPU |

La comparativa con Llama-3.1-8B-Instruct se incluye por tamano y categoria, aunque no se dispone de benchmarks directos en la informacion proporcionada. La diferencia clave de la version de Xylolabs es su orientacion a Tensix y su esquema de cuantizacion BFP, no disponible en las alternativas.

## Limitaciones y advertencias

- La model card declara solo ingles como idioma soportado, aunque el modelo base es multilingue; el rendimiento en otros idiomas puede degradarse tras la cuantizacion.
- La divergencia KL de 0,03451 en BFP4 indica una perdida de fidelidad no trivial respecto a bf16; para tareas sensibles a la precision (matematicas, codigo critico) se recomienda usar BFP8 (KL 0,00154).
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B-Instruct-1M, no mitigado por la cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base conserva sus propios terminos; se recomienda revisar el NOTICE y la licencia del modelo base.
- El modelo esta optimizado para NPU Tensix; su uso en GPU requiere la version sin empaquetar y no aprovecha las ventajas de rendimiento del hardware original.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion, por lo que la evaluacion de calidad se limita a la metrica KL.
- El repositorio tiene 40,4 GB en total, lo que exige espacio en disco considerable si se descargan todas las carpetas.
- Las carpetas empaquetadas requieren tensix-runner 1cd8d64 o posterior; versiones anteriores pueden no cargarlas correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner (commit referenciado): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Paper Qwen2.5-1M Technical Report: https://arxiv.org/abs/2501.15383
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
