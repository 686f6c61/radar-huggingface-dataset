# opennotai/tpg-6.3-astra

## Resumen

TPG 6.3 Astra es un artefacto sintético publicado en Hugging Face por el usuario opennotai que declara 58.547.944 billones de parámetros (58,547944 cuatrillones) y 7,318493 petabytes de pesos lógicos. No se trata de un modelo de lenguaje entrenado: la propia model card indica explícitamente que los pesos son datos generados, mayoritariamente bytes `0x00` con contadores de bloque de 8 bytes, empaquetados como tensores `U8`. No hay entrenamiento, inteligencia ni inferencia útil asociada.

El propósito del artefacto es demostrar el mecanismo de deduplicación de Xet del Hub de Hugging Face: las 15.288 entradas de shards `*.safetensors` son referencias server-side a solo 7 blobs base distintos, de modo que el upload físico real son pocos megabytes aunque el payload lógico declarado alcance petabytes. El número de parámetros se calcula aplicando el contrato de modelos 1-bit (8 parámetros por byte, `num_bits: 1` en `quantization_config`), no midiendo capacidad computacional alguna.

Es relevante únicamente como caso de estudio de ingeniería de artefactos y de los límites del contrato de metadatos del Hub, no como modelo utilizable. Cualquier evaluación de capacidades, benchmarks o despliegue carece de sentido técnico: los benchmarks publicados son todos 0.0 salvo una métrica humorística ("Being Huge On The Hub", 100.0).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto sintético; tensores `model.packed_<n>_<token>.weight` de forma irregular, sin arquitectura de red declarada) |
| Parámetros totales | 58.547.944.000.000.000 declarados (58,547944 cuatrillones) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `U8` empaquetado con `num_bits: 1` (pack-quantized, 8 parámetros por byte) |
| Idiomas soportados | en, pt (declarados en metadatos; sin capacidad real de procesamiento) |
| Licencia | MIT |
| Formato de pesos | safetensors (15.288 shards, 7 blobs base distintos) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal. El `config.json` declara un grupo `pack-quantized` por tensor con `num_bits: 1`, y los tensores tienen formas irregulares (por ejemplo `[805048, 710696]`) sin dimensiones redondas, diseñadas para maximizar el volumen lógico declarado. Los datos son generados sintéticamente: relleno de `0x00` con contadores de bloque de 8 bytes.

No hubo entrenamiento, ni dataset, ni RLHF/DPO, ni ninguna innovación de inferencia (atención, decodificación especulativa, etc.). La única técnica destacable es la publicación distribuida mediante Xet: cada uno de los 7 blobs base se sube una vez y las 15.288 entradas restantes se crean como copias server-side (`CommitOperationCopy`), lo que reduce el upload físico a pocos megabytes frente a los 7,318493 PB lógicos.

## Capacidades

- Generación de texto: no disponible.
- Razonamiento, código, matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas en/pt son solo metadatos).
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Única función verificable: servir como demostración reproducible del mecanismo de deduplicación Xet del Hub y del contrato de conteo de parámetros de modelos 1-bit.

## Casos de uso

- Estudio del mecanismo Xet del Hub: replicar la publicación de 15.288 shards referenciando 7 blobs base para medir el ahorro de almacenamiento y el comportamiento de la deduplicación server-side.
- Verificación de contratos de metadatos: usar el artefacto para comprobar cómo el Hub calcula y muestra el número de parámetros a partir de `quantization_config` con `num_bits: 1`, y dónde fallan las validaciones de tamaño.
- Pruebas de estrés de herramientas de descarga: validar cómo se comportan clientes como `huggingface_hub`, `hf_transfer` o gestores de caché ante un repositorio con miles de entradas que apuntan a los mismos blobs.
- Docencia sobre integridad de artefactos: ilustrar la diferencia entre tamaño lógico declarado y tamaño físico real, y por qué los metadatos de un repositorio no garantizan capacidad del modelo.
- Auditoría de repositorios sospechosos: servir de patrón de referencia para detectar artefactos que inflan métricas (parámetros, tamaño) sin contenido computacional.
- Reproducción del paquete generador: el autor remite a `TPG-6.3-Astra-Xet-Ultra-Scale`, que incluye generadores, manifiestos y verificadores, útil para reproducir el experimento de forma aritmética y verificable.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en "float0" con batch size 0:

| Benchmark | TPG 6.3 Astra |
|---|---|
| Terminal Bench 2.1 | 0.0 |
| NL2Repo | 0.0 |
| CyberGym | 0.0 |
| DeepSWE | 0.0 |
| Agents' Last Exam | 0.0 |
| Being Huge On The Hub | 100.0 |

No hay resultados de benchmarks reales (MMLU, HumanEval, GSM8K u otros) porque el artefacto no ejecuta inferencia. Los valores anteriores son parte de la demostración y no miden capacidad alguna.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay inferencia posible.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Despliegue (vLLM, llama.cpp, Ollama, TGI): no soportado; ningún runtime cargará tensores `U8` empaquetados sin arquitectura asociada.
- Almacenamiento: descargar el repositorio completo implicaría mover hasta 7,318493 PB lógicos si no se aprovecha la deduplicación; en la práctica, los 7 blobs base suman del orden de terabytes (shards de ~444 GB a ~498 GB cada uno según la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en la categoría de "modelo de lenguaje" porque TPG 6.3 Astra no es un modelo funcional. Frente a modelos reales de tamaño declarado similar (que no existen en el ecosistema abierto) o frente a artefactos de prueba del Hub, la comparación de parámetros, contexto o rendimiento carece de sentido. Se indica "no disponible" en lugar de inventar referencias.

## Limitaciones y advertencias

- No es un modelo utilizable: no genera texto, no razona y no ejecuta código; cualquier intento de inferencia fallará.
- Los 58,547944 cuatrillones de parámetros son un cálculo aritmético sobre bytes lógicos, no una medida de capacidad.
- Los benchmarks publicados (todos 0.0) confirman la ausencia de rendimiento real; la métrica de 100.0 es humorística.
- Riesgo de confusión en pipelines automatizados: herramientas que indexan el Hub por número de parámetros o tamaño podrían clasificar erróneamente este repositorio.
- Coste de almacenamiento: descargar sin deduplicación puede consumir recursos desproporcionados.
- Idiomas declarados (en, pt) sin soporte efectivo.
- Licencia MIT: permite uso comercial del artefacto, pero al no haber funcionalidad, la licencia es irrelevante en la práctica; no otorga ninguna garantía de calidad.
- Fecha de creación futura en los metadatos (2026-12-13), lo que conviene verificar antes de tratarlo como referencia estable.

## Enlaces

- Hugging Face: https://huggingface.co/opennotai/tpg-6.3-astra
- Paquete de reproducción citado en la model card: `TPG-6.3-Astra-Xet-Ultra-Scale` (referenciado por el autor; no se ha localizado URL directa en la información disponible)
- Documentación de Xet del Hub: no disponible en la información proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles
