# quant-mind/Nemotron-Cascade-3-30B-A3B-DFlash2-leventct-Q8-Granite

## Resumen

DFlash2-leventct-Q8-Granite es una versión cuantizada del modelo drafter DFlash2 de Nemotron-Labs, publicada por el usuario quant-mind. Se trata de un modelo auxiliar de decodificación especulativa pensado para acelerar la inferencia del modelo principal Nemotron-Labs Cascade 3 30B-A3B, un transformer MoE de 30.000 millones de parámetros totales y 3.000 millones activos. El repositorio contiene exclusivamente el drafter, no el modelo completo.

La ficha resulta relevante para desarrolladores que despliegan el modelo Cascade 3 30B-A3B en el motor de inferencia Granite, un runtime optimizado para dos RTX 3090 en paralelo tensorial. El archivo `.granite` generado no es compatible con GGUF ni safetensors: solo puede leerse con Granite. Se publica bajo licencia OpenMDW 1.1 con el propósito específico de servir como drafter especulativo (`--drafter drafter.granite --spec 8`) junto al modelo principal cuantizado.

El modelo base proviene de `leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2` en el commit `1f5c1ff5`, al que se le aplicó una ronda de cuantización Q8_0 únicamente a las proyecciones, manteniendo el resto de tensores en BF16 originales. El tamaño del repositorio es de 0,7 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con decodificación especulativa (drafter) sobre base MoE |
| Parámetros totales | no disponible (repo de 0,7 GB; el modelo base tiene 30B totales) |
| Parámetros activos | no disponible (el modelo base tiene 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 en proyecciones; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | `.granite` (exclusivo del motor Granite; no es GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa derivado de DFlash2, diseñado para trabajar emparejado con el modelo principal Nemotron-Labs Cascade 3 30B-A3B. La cuantización aplicada es mínima: solo las matrices de proyección se redondearon de BF16 a Q8_0 en una única pasada, conservando el resto de tensores exactamente como en el checkpoint original. No se han publicado detalles sobre el entrenamiento del modelo base en la información disponible.

El archivo resultante debe cargarse con el motor Granite usando los flags `--drafter drafter.granite --spec 8`, junto al modelo principal cuantizado `quant-mind/Nemotron-Cascade-3-30B-A3B-LayerFit-Q5-Granite`. El drafter no puede ejecutarse de forma autónoma. El checksum SHA-256 del archivo publicado es `a9a360455043b8bace1bd4ad6cb7e14b49ce787007f35510b144b4a1ad5202cc`.

## Capacidades

- Decodificación especulativa para acelerar la generación del modelo principal Cascade 3 30B-A3B.
- Integración con el motor Granite en configuración de dos RTX 3090 en tensor parallel.
- Generación de texto en pipelines de text-generation (heredada del modelo base).
- Soporte de razonamiento y código: no disponible (no especificado en la información).
- Tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.
- Modo pensamiento o capacidades especiales adicionales: no disponible.

## Casos de uso

- Aceleración de inferencia del modelo Cascade 3 30B-A3B en entornos de dos RTX 3090: el drafter se carga con `--drafter drafter.granite --spec 8` para reducir la latencia de generación mediante decodificación especulativa, aprovechando que la cuantización Q8_0 de las proyecciones reduce el ancho de banda de memoria frente al checkpoint BF16.
- Servidores de generación de texto con presupuesto de VRAM ajustado: al ocupar 0,7 GB, el drafter añade una sobrecarga mínima al despliegue principal en Granite, permitiendo mejores tasas de tokens por segundo en GPUs consumer.
- Experimentación con decodificación especulativa: investigadores que quieran medir el speedup de DFlash2 sobre Cascade 3 30B-A3B pueden reproducir la configuración del autor con este archivo y el modelo principal recomendado.
- Documentación de referencia de cuantización selectiva: el enfoque de cuantizar solo proyecciones a Q8_0 y preservar el resto en BF16 sirve como caso de estudio para pipelines de cuantización de drafters donde la fidelidad del muestreo es crítica.
- Integración en pipelines de text-generation de Hugging Face: el repositorio declara `pipeline: text-generation`, por lo que puede listarse y versionarse como artefacto de despliegue reproducible mediante su SHA-256.
- Reproducción de benchmarks de inferencia: permite comparar latencias con y sin drafter en el mismo hardware, aislando el efecto de la decodificación especulativa en la arquitectura Cascade 3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el drafter: aproximadamente 0,7 GB (tamaño del repositorio); debe sumarse a la VRAM del modelo principal Cascade 3 30B-A3B quantizado.
- GPU objetivo: dos RTX 3090 en tensor parallel, configuración soportada explícitamente por el motor Granite.
- GPU compatibles adicionales: no disponible (no se documentan otras configuraciones).
- Cabe en GPU consumer: sí, el drafter por sí solo ocupa menos de 1 GB, aunque requiere coexistir con el modelo principal.
- Opciones de despliegue: exclusivamente el motor Granite (`https://github.com/quantforge-br/granite`); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (no se publican métricas de speedup).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño repo | Formato | Motor de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| quant-mind/Nemotron-Cascade-3-30B-A3B-DFlash2-leventct-Q8-Granite | Drafter cuantizado Q8_0 | 0,7 GB | `.granite` | Granite | OpenMDW 1.1 | Hugging Face |
| leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 | Drafter original BF16 | no disponible | checkpoint original | no disponible | no disponible | Hugging Face |
| quant-mind/Nemotron-Cascade-3-30B-A3B-LayerFit-Q5-Granite | Modelo principal cuantizado Q5 | no disponible | `.granite` | Granite | no disponible | Hugging Face |

No se dispone de información sobre benchmarks ni de otros drafters cuantizados comparables en la información proporcionada.

## Limitaciones y advertencias

- El archivo `.granite` solo puede leerse con el motor Granite; no funciona en GGUF, safetensors, vLLM, llama.cpp ni Ollama.
- El drafter no puede ejecutarse de forma autónoma: necesita el modelo principal (`quant-mind/Nemotron-Cascade-3-30B-A3B-LayerFit-Q5-Granite`) y los flags `--drafter` y `--spec`.
- La cuantización Q8_0 aplicada a las proyecciones puede introducir pequeñas desviaciones respecto al drafter original en BF16; no se han publicado evaluaciones de impacto en aceptación especulativa.
- Idiomas soportados no disponibles en la información; el comportamiento multilingüe no puede verificarse.
- Licencia OpenMDW 1.1: consultar el archivo LICENSE del repositorio para las restricciones concretas de uso comercial antes de producción.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: es un artefacto recién publicado sin validación comunitaria.
- No se documentan sesgos ni riesgos de alucinación específicos de este artefacto; las limitaciones del modelo base no están publicadas en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quant-mind/Nemotron-Cascade-3-30B-A3B-DFlash2-leventct-Q8-Granite
- Modelo base (drafter original): https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Modelo principal recomendado: https://huggingface.co/quant-mind/Nemotron-Cascade-3-30B-A3B-LayerFit-Q5-Granite
- Motor de inferencia Granite: https://github.com/quantforge-br/granite
- Licencia OpenMDW 1.1: fichero LICENSE dentro del repositorio
