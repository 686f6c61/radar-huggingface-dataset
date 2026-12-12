# Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo vision-lenguaje Qwen3-VL-8B-Instruct de Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base resuelve tareas multimodales de imagen-texto: comprension visual, OCR, razonamiento espacial, video y generacion de codigo a partir de capturas. Esta variante conserva la arquitectura original pero reempaqueta los pesos en tiles Tensix con cuantizacion mixta bfloat4/bfloat8.

El interes practico esta en que permite desplegar un VLM de 8.7 mil millones de parametros en hardware NPU de Tenstorrent sin GPU convencional, con un coste de fidelidad medido (KL medio de 0.0253 frente a BF16). El repo ocupa 8.3 GB empaquetado y requiere el runtime tensix-runner (build e4361257 o posterior). La licencia es Apache 2.0, igual que el modelo base.

No es un modelo nuevo: es un artefacto de despliegue. Quien busque pesos para transformers en GPU debe usar el modelo base; quien tenga hardware Tensix y quiera inferencia local de un VLM con contexto nativo de 256K encontrara aqui una via empaquetada y lista para cargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL), pesos reempaquetados en tiles Tensix |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 256K nativo, expandible a 1M (segun model card del base) |
| Tipos de cuantizacion | MLP en bfloat4_b; atencion en bfloat8_b; resto en bf16; almacenado como tiles Tensix |
| Idiomas soportados | en, ko (declarados en el repo); el base soporta mas idiomas, no detallados aqui |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tile bytes (tensix_pack.json, quant4.json); safetensors como tag del repo; desmpaquetable a bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer denso multimodal con mejoras arquitectonicas propias de la familia Qwen3-VL: Interleaved-MRoPE para asignacion de frecuencias posicionales sobre tiempo, ancho y altura (clave para video de larga duracion) y DeepStack para fusion profunda de caracteristicas visuales en varias capas del decoder. Incorpora ademas mejoras de grounding 2D y 3D, OCR ampliado a 32 idiomas y contexto nativo de 256K tokens expandible a 1M.

Sobre el entrenamiento del base no se aportan detalles en la informacion disponible (numero de tokens, composicion del dataset, etapas de RLHF/DPO). Esta variante concreta no reentrena: aplica cuantizacion post-entrenamiento con el toolkit tensix-bfp-gptq (v0.1.0) y empaqueta los pesos en el formato de tiles que consume tensix-runner. La fidelidad declarada es un KL medio de 0.0253 frente a BF16, con un historico de ajuste: el 27 de noviembre de 2026 se paso de un KL de 0.0318 a 0.0253 y de 6.40 a 7.15 GB al adoptar una mezcla distinta en las capas MLP.

## Capacidades

- Generacion de texto y comprension lectora a nivel de LLM puro, con fusion texto-vision sin perdida segun el autor del base.
- Percepcion y razonamiento visual: descripcion de imagenes, VQA, analisis de graficos y diagramas.
- OCR robusto en 32 idiomas, con tolerancia a baja luz, desenfoque e inclinacion, y mejor parsing de estructura en documentos largos.
- Razonamiento espacial: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y 3D.
- Comprension de video de horas de duracion con indexacion a nivel de segundo.
- Generacion de codigo a partir de imagenes o video (Draw.io, HTML/CSS/JS).
- Agente visual: reconocimiento de elementos de GUI de PC y movil, invocacion de herramientas y ejecucion de tareas multi-paso.
- Razonamiento STEM y matematicas con analisis causal y respuestas basadas en evidencia.
- Soporte multilingue: el repo declara en y ko; el base amplia cobertura no detallada aqui.

## Casos de uso

- Digitalizacion de documentos con OCR multilingue: extraccion de texto y estructura de facturas, contratos o formularios escaneados en entornos con iluminacion deficiente, aprovechando las 32 lenguas OCR del base y el contexto largo para procesar documentos completos sin trocear.
- Automatizacion de agentes de GUI: el modelo reconoce elementos de interfaz, entiende su funcion y encadena acciones sobre escritorio o movil, util para testing de aplicaciones y RPA sobre hardware Tensix de bajo consumo.
- Analisis de video de vigilancia o industrial: indexacion a nivel de segundo y recall completo sobre grabaciones de horas, adecuado para revision de incidentes y auditoria de procesos.
- Asistencia a desarrolladores frontend: generacion de maquetas HTML/CSS/JS o diagramas Draw.io a partir de capturas de diseno, integrable en un pipeline de prototipado rapido.
- Inferencia en el borde con NPU: despliegue en Wormhole o Blackhole cuando no hay GPU disponible o se busca eficiencia energetica, con un footprint de 8.3 GB empaquetado.
- Razonamiento STEM sobre figuras: resolucion de problemas de fisica o geometria que requieren interpretar diagramas y justificar el resultado, con grounding espacial 2D/3D.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes subidas por usuarios en un servicio con restricciones de privacidad que exige inferencia local.

## Benchmarks y rendimiento

La model card reporta unicamente la fidelidad de cuantizacion frente a BF16, no resultados de tareas estandar:

| Metrica | Valor |
|---|---|
| KL medio a BF16 | 0.0253 |
| Tamano empaquetado | 8.316 GB |
| Version previa (mezcla MLP anterior) | KL 0.0318, 6.40-7.15 GB |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, MMMU, DocVQA) en la informacion disponible para esta variante. Para cifras del modelo base debe consultarse la model card de Qwen/Qwen3-VL-8B-Instruct.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole. No esta pensado para GPU.
- VRAM: no aplica; el consumo es de memoria del acelerador Tensix, con un peso empaquetado de 8.316 GB mas overhead de runtime.
- GPU recomendadas: ninguna; para GPU usar el modelo base en bf16 o una cuantizacion GGUF/AWQ.
- Consumer GPU: no compatible tal cual; requiere desmpaquetar a bf16 con tensix_bfp.packed y entonces necesitaria del orden de 17 GB en bf16, fuera de la mayoria de tarjetas de consumo.
- Despliegue: tensix-runner (build e4361257 o posterior); el comando es `tensix-runner run <carpeta>/bfp4-packed "<prompt>"`. Para transformers, desmpaquetar primero a bf16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4 | 8.77B | 256K (1M expandible) | Tiles Tensix BFP4/BFP8, NPU Tenstorrent | Apache 2.0 | Hugging Face, 106 descargas |
| Qwen/Qwen3-VL-8B-Instruct | 8.77B | 256K (1M expandible) | Safetensors bf16, GPU/CPU | Apache 2.0 | Hugging Face, upstream oficial |
| Qwen2.5-VL-7B-Instruct | ~7B | 128K | Safetensors, GPU | Apache 2.0 | Hugging Face |

La comparativa de rendimiento frente a alternativas no esta disponible: no hay benchmarks de tareas publicados para esta variante ni cifras cruzadas en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en NPU Tensix con tensix-runner e4361257 o superior; no es portable a GPU sin desmpaquetar.
- Fidelidad degradada: la cuantizacion mixta bfloat4/bfloat8 introduce un KL de 0.0253 frente a BF16; en tareas sensibles (OCR de caracteres raros, matematicas exactas) puede haber degradacion adicional no medida.
- Idiomas declarados limitados a en y ko en el repo; el rendimiento real en castellano no esta verificado en esta variante.
- Riesgo de alucinacion inherente al modelo base, especialmente en descripcion de imagenes ambiguas y OCR de baja calidad.
- Sesgos del modelo base no documentados en la informacion disponible.
- Caveat de empaquetado: la carpeta bfp4/ sin empaquetar se elimino el 12 de diciembre de 2026; solo queda bfp4-packed/, lo que obliga a usar el runtime o el desmpaquetador.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE por los cambios respecto al base.
- Advertencia de produccion: al ser un artefacto de cuantizacion con pocas descargas (106) y sin benchmarks de tareas, requiere validacion propia antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Toolkit de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Qwen Chat: https://chat.qwenlm.ai/
- Paper Qwen3-VL (referencia arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (referencia arXiv 2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (referencia arXiv 2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (referencia arXiv 2308.12966): https://arxiv.org/abs/2308.12966
- Benchmarks de la variante: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
