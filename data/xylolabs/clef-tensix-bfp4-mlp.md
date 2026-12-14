# Xylolabs/clef-Tensix-BFP4-MLP

## Resumen

Clef-Tensix-BFP4-MLP es una versión cuantizada para aceleradores Tenstorrent Tensix del modelo Cloudflare/clef, un modelo de decisión y clasificación de texto. Lo desarrolla Xylolabs, que aplica su herramienta de cuantización por bloques de coma flotante (block floating point, BFP) sobre el modelo base de Cloudflare para que pueda ejecutarse en NPUs Wormhole y Blackhole mediante la pila tt-metal/ttnn.

El modelo no es un generador de texto generalista, sino un modelo de decisión: recibe un estado estructurado (por ejemplo, los campos de una factura) y una serie de preguntas tipadas con opciones, y devuelve distribuciones de probabilidad sobre las opciones permitidas para cada pregunta. Es relevante porque demuestra que es viable cuantizar a BFP4 las proyecciones MLP y a BFP8 la atención y las capas DeltaNet con una divergencia KL media de solo 0,00939 frente a BF16, manteniendo el formato de pesos empaquetado para Tensix.

El repositorio ocupa 55,0 GB y contiene los pesos en `bfp4/` junto con scripts de empaquetado y verificación. El modelo base Cloudflare/clef combina atención con capas DeltaNet, una arquitectura híbrida que no es un transformer puro. Los idiomas declarados son inglés y coreano, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: atención + DeltaNet (modelo de decisión, base Cloudflare/clef) |
| Parametros totales | no disponible (recuento sin verificar; no inferir del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los registros de evaluación van de 152 a 16.384 tokens) |
| Tipos de cuantizacion | MLP en bfloat4_b (BFP4); atención y DeltaNet en bfloat8_b (BFP8); resto en bf16 |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (ttnn), con índice `model.safetensors.index.json` y metadatos `quant4.json` |

## Arquitectura y entrenamiento

La arquitectura del modelo base Cloudflare/clef es híbrida: combina mecanismos de atención con capas DeltaNet (una variante de atención lineal con estado recurrente). Sobre esa base, Xylolabs aplica cuantización block floating point selectiva por tipo de capa: las proyecciones MLP se cuantizan a BFP4 (`bfloat4_b`), mientras que atención y DeltaNet se mantienen en BFP8 (`bfloat8_b`) y el resto de pesos permanece en bf16. El resultado empaquetado ocupa 23,59 GB frente a los 55,0 GB del repositorio completo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La innovación técnica destacable es el propio pipeline de cuantización BFP para Tensix: los pesos se almacenan en el layout matricial [in, out] que espera TT-NN, se empaquetan con `pack_tensix.py` y se validan con `verify_grid.py`, permitiendo round-trip a dispositivo con `--device`. La evaluación de fidelidad se hace comparando las distribuciones sobre opciones permitidas en 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens.

## Capacidades

- Clasificación y decisión sobre opciones: dado un estado estructurado y preguntas tipadas, devuelve probabilidades por opción.
- Preguntas de tipo elección (`choice`) con criterios definidos y preguntas de tipo `noul` (sí/no u opción única).
- Procesamiento de registros largos, con evaluación hasta 16.384 tokens.
- Soporte multilingüe limitado a inglés y coreano.
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn.
- Inferencia en CUDA con Transformers 5.23.0 y PyTorch para validación y desarrollo.
- No se documentan capacidades de generación libre, tool calling, agentes, visión ni audio.

## Casos de uso

- Validación de facturas y documentos financieros: el modelo recibe el estado de una factura (proveedor, importe, moneda, estado) y responde preguntas tipadas como si está pagada o vencida, devolviendo probabilidades por opción para umbralizar en un pipeline de cuentas por pagar.
- Triaje de tickets de soporte: con un estado estructurado del ticket y preguntas de elección sobre categoría y urgencia, se obtiene una distribución de probabilidad que permite enrutar automáticamente sin generar texto libre.
- Moderación y clasificación de contenido en inglés y coreano: al ser un modelo de decisión, encaja en flujos donde se necesita una etiqueta con puntuación de confianza en lugar de una respuesta generativa.
- Despliegue en hardware Tenstorrent: el formato empaquetado BFP4/BFP8 permite servir el modelo en NPUs Wormhole o Blackhole, útil en entornos que buscan eficiencia energética fuera de GPU.
- Extracción de decisiones en pipelines de datos: integrado como clasificador de opciones sobre registros JSON, puede alimentar sistemas de reglas o de auditoría con probabilidades calibradas.
- Evaluación de fidelidad de cuantización: el repositorio incluye scripts de verificación (`pack_tensix.py`, `verify_grid.py`) que sirven como caso de uso para validar despliegues cuantizados antes de producción.
- Procesamiento de documentos largos: con registros de hasta 16.384 tokens evaluados, es adecuado para contratos o expedientes donde varias preguntas se resuelven sobre el mismo estado extenso.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 (BFP4 MLP + BFP8 atención/DeltaNet) | 0,0093908380 |
| Registros evaluados | 44 |
| Preguntas evaluadas | 55 |
| Preguntas etiquetadas | 40 |
| Rango de longitud de registros | 152 a 16.384 tokens |
| Tamano empaquetado | 23,59 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos.
- GPU recomendadas: el ejemplo de la model card usa CUDA con Transformers 5.23.0 y PyTorch; no se especifican modelos de GPU concretos.
- NPUs objetivo: Tenstorrent Wormhole y Blackhole con tt-metal/ttnn, usando `ttnn.bfloat4_b` y `ttnn.bfloat8_b` en `TILE_LAYOUT` y `DRAM_MEMORY_CONFIG`.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: Transformers con código personalizado (`joint_schema_model`) en CUDA; tt-metal/ttnn para Tensix; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-Tensix-BFP4-MLP | no disponible | no disponible (evaluado hasta 16.384 tokens) | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Cloudflare/clef (base) | no disponible | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Otras variantes cuantizadas de clef | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de decisión, no generativo: no produce texto libre ni respuestas abiertas; solo distribuciones sobre opciones predefinidas.
- Idiomas limitados a inglés y coreano; el rendimiento en otros idiomas no está documentado.
- La cuantización BFP4/BFP8 introduce una divergencia respecto a BF16 (KL media de 0,00939); en dominios sensibles conviene validar con los scripts incluidos antes de producción.
- El recuento de parámetros no está verificado; no debe usarse para estimar VRAM ni requisitos de despliegue.
- El repositorio incluye código personalizado (`joint_schema_model`, `pack_tensix.py`, `verify_grid.py`), lo que añade superficie de mantenimiento y exige revisar el código antes de ejecutarlo.
- Requiere Transformers 5.23.0 y PyTorch con CUDA para el flujo de referencia; versiones distintas pueden no ser compatibles.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; al ser un clasificador, el riesgo se traslada a etiquetas erróneas con alta confianza.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos de cambios (`NOTICE`) y la licencia del código de Cloudflare y de las herramientas de Xylolabs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramientas v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Benchmarks completos: https://huggingface.co/Xylolabs/clef-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
