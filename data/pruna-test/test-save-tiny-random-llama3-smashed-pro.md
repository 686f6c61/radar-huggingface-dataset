# pruna-test/test-save-tiny-random-llama3-smashed-pro

## Resumen

`pruna-test/test-save-tiny-random-llama3-smashed-pro` es un artefacto de prueba publicado por la organización pruna-test dentro del ecosistema de la librería Pruna, un framework de optimización de modelos orientado a desarrolladores. El modelo se presenta como una versión "smashed" (comprimida y optimizada) de un checkpoint Llama 3 de tamaño diminuto con pesos aleatorios, generado para validar el flujo de guardado y carga de la herramienta Pruna Pro. No es un modelo entrenado para tareas reales: sus 4.111.696 parámetros corresponden a una arquitectura Llama 3 de juguete con inicialización aleatoria, sin corpus de entrenamiento ni ajuste fino.

El interés de esta ficha no está en el modelo en sí, sino en lo que documenta: el formato de configuración `smash_config.json` que Pruna genera al aplicar optimizaciones, y la API `PrunaProModel.from_pretrained` para cargar modelos comprimidos conservando las transformaciones aplicadas. En este caso concreto, todas las técnicas del catálogo (AWQ, GPTQ, HQQ, torchao, torch.compile, quantización FP8/FP4, atención lineal, poda estructurada, etc.) aparecen desactivadas, por lo que el checkpoint resultante equivale funcionalmente al modelo base sin compresión efectiva.

Es relevante ahora como referencia técnica para quien integre Pruna en su pipeline: permite inspeccionar el esquema completo de flags de optimización, entender qué se guarda junto a los pesos y comprobar cómo se serializa una configuración de compresión antes de aplicarla a modelos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama 3 (checkpoint de prueba aleatorio) |
| Parametros totales | 4.111.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el checkpoint; el esquema Pruna soporta AWQ, GPTQ, HQQ, LLM.int8, FP8, FP4, torchao, quanto (todos desactivados en este artefacto) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria de carga | transformers / pruna_pro |
| Tamano del repo | 0.0 GB (indicado por Hugging Face) |
| Descargas | 3203 |
| Fecha de creacion | 2025-10-02 |

## Arquitectura y entrenamiento

El checkpoint sigue la arquitectura Llama 3 en su variante mínima: transformer decoder-only con atención causal, pensado para pruebas de integración. El modelo base citado en la model card es `HuggingFaceM4/tiny-random-Llama3ForCausalLM`, un checkpoint de inicialización aleatoria ampliamente usado en tests de la librería transformers. No hay información sobre datos de entrenamiento, número de tokens, composición del corpus ni fases de RLHF o DPO, porque no ha habido entrenamiento: los pesos son aleatorios.

La innovación técnica que documenta el artefacto es el sistema de "smash" de Pruna: un pipeline que aplica técnicas de compresión, cuantización, poda, caching y compilación sobre un modelo existente y guarda la configuración resultante en `smash_config.json`. En este caso, el fichero lista más de 60 flags de optimización, todos en `false`, con `device: "cpu"`, `batch_size: 1` y `load_fns: ["transformers"]`. Es decir, el modelo se guardó sin aplicar ninguna transformación efectiva, lo que lo convierte en un caso de prueba del mecanismo de serialización más que de compresión real.

## Capacidades

- Generación de texto a nivel de arquitectura: el modelo puede ejecutar `generate()` mediante transformers, pero al tener pesos aleatorios la salida es incoherente.
- Carga mediante `PrunaProModel.from_pretrained`, que aplica la configuración de smash almacenada.
- Compatibilidad con text-generation-inference y endpoints_compatible según los tags del repositorio.
- Soporte de tool calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Validación de pipelines de compresión: sirve para comprobar que el flujo `save`/`load` de Pruna Pro serializa y restaura correctamente un modelo sin aplicar optimizaciones, antes de pasar a checkpoints reales.
- Test de integración en CI: al pesar prácticamente nada y cargar en CPU, se puede usar como fixture en tests automatizados que verifiquen la API de Pruna sin consumir GPU.
- Pruebas de compatibilidad con transformers: permite verificar que una versión concreta de transformers carga checkpoints Llama 3 de tamaño mínimo con la configuración de Pruna.
- Referencia de esquema de configuración: útil para inspeccionar la estructura completa de `smash_config.json` y diseñar configuraciones propias de compresión.
- Desarrollo de herramientas de inspección: sirve como entrada controlada para scripts que analicen flags de optimización o generen informes de compresión.
- Docencia y demos de la librería: permite mostrar el ciclo completo de Pruna en un portátil sin requisitos de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (4,1 M de parámetros); en la práctica cabe en CPU.
- GPU recomendadas: ninguna específica; cualquier GPU consumer (RTX 3060 o superior) es sobrada.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: transformers, pruna_pro, text-generation-inference (según tags), llama.cpp no aplicable directamente porque el flag `llama_cpp` está desactivado.
- Latencia y throughput: no disponible; al ser un modelo de prueba no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| pruna-test/test-save-tiny-random-llama3-smashed-pro | 4,1 M | no disponible | Artefacto de prueba de Pruna | no disponible |
| HuggingFaceM4/tiny-random-Llama3ForCausalLM | ~4 M | no disponible | Checkpoint aleatorio para tests de transformers | no disponible |
| hf-internal-testing/tiny-random-LlamaForCausalLM | ~4 M | no disponible | Fixture de tests de transformers | no disponible |

Los tres son checkpoints de prueba con pesos aleatorios; la diferencia es que el de Pruna incluye la configuración de smash y la API de carga de Pruna Pro.

## Limitaciones y advertencias

- No es un modelo funcional: los pesos son aleatorios y la generación de texto no tiene sentido.
- No debe usarse en producción ni para evaluación de calidad.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas y contexto no documentados.
- Riesgo de confusión: el nombre incluye "llama3" y "pro", pero no guarda relación con modelos Llama 3 reales ni con versiones Pro de Meta.
- El flag `device: "cpu"` en la configuración sugiere que se guardó en CPU; la carga en GPU puede requerir ajustes manuales.
- Todas las optimizaciones del catálogo Pruna están desactivadas, por lo que no sirve para medir ganancias de compresión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pruna-test/test-save-tiny-random-llama3-smashed-pro
- Modelo base citado: https://huggingface.co/HuggingFaceM4/tiny-random-Llama3ForCausalLM
- Repositorio de Pruna: https://github.com/PrunaAI/pruna
- Documentación de Pruna: https://docs.pruna.ai/en/stable/
- Twitter de Pruna AI: https://twitter.com/PrunaAI
- GitHub de Pruna AI: https://github.com/PrunaAI
- LinkedIn de Pruna AI: https://www.linkedin.com/company/93832878/
- Discord de Pruna AI: https://discord.gg/JFQmtFKCjd
- Reddit de Pruna AI: https://www.reddit.com/r/PrunaAI/
