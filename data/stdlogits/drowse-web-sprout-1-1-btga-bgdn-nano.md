# stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano

## Resumen

drowse-web-sprout-1.1-btga-bgdn-nano es un modelo base de completado de texto derivado de stdlogits/sprout-1.1, publicado por stdlogits como artefacto para drowse.ai, una aplicación que ejecuta modelos en el navegador mediante WebGPU. Su propósito es servir de sustrato interpretable: el motor melatonin puede leer y dirigir la generación en tiempo de inferencia, con lentes de representación (R lens y S lens) distribuidas en un repositorio hermano.

El repositorio contiene pesos cuantizados, el tokenizador y un paquete de geometría con estadísticas neutras y variedades conceptuales por contexto. Los pesos se han cuantizado a 4 bits mediante GPTQ en grupos de 32 con escala float16, manteniendo las proyecciones a_proj y b_proj de la capa DeltaNet y los mapas bilineales en float16.

Con un tamaño de repositorio de 0,3 GB, el modelo está orientado a ejecución local en navegador, no a servir como API en la nube. No cuenta con descargas ni valoraciones en el momento de consulta, y la model card no documenta datos de entrenamiento, benchmarks ni idiomas cubiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capa DeltaNet (arquitectura detallada no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 2048 y 4096 tokens (dos configuraciones) |
| Tipos de cuantizacion | q4f32_1 (pesos de 4 bits, cómputo en float32; GPTQ en grupos de 32 con escala float16) |
| Idiomas soportados | no disponible |
| Licencia | mixed-artifact-licenses (licencia "other" por componente) |
| Formato de pesos | artefactos de navegador del motor melatonin; safetensors y GGUF no disponibles |

## Arquitectura y entrenamiento

La model card indica que se trata de un modelo base de completado "bruto" (raw-completion) y menciona una capa DeltaNet con proyecciones `a_proj` y `b_proj`, lo que apunta a una arquitectura híbrida que combina atención con un mecanismo de tipo DeltaNet/SSM. No se especifica el número de capas, dimensiones ocultas, cabeceras ni el número total de parámetros. La relación con el modelo base es de cuantización: `base_model_relation: quantized` y origen en el commit `2624abaa9bf644efb3285d2a12ea1a7ce08be4bf` de `stdlogits/sprout-1.1` con la variante `nano-DBC-s1`.

La conversión a 4 bits se documentada mediante `browser-runtime/convert_q4_artifacts.py` del repositorio `stdlogits/drowse.ai`, que aplica GPTQ con grupos de 32 y una escala float16 por grupo. Las proyecciones `a_proj` y `b_proj` de DeltaNet y los mapas bilineales permanecen en float16. El paquete de geometría (estadísticas neutras y variedades conceptuales por contexto) se ajusta con melatonin mediante `webui/scripts/build-hosted-whitener.mjs`. No hay datos sobre volumen o composición del dataset de entrenamiento, ni sobre técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto por completado (raw completion): el modelo no está presentado como instructivo ni ajustado con instrucciones.
- Ejecución en navegador mediante WebGPU con el motor melatonin.
- Interpretabilidad y direccionamiento en tiempo de generación: el motor lee y dirige la activación, apoyándose en las lentes R y S del repositorio hermano de instrumentos.
- Geometría de conceptos por contexto: el paquete de geometría incluye variedades conceptuales por defecto para cada longitud de contexto (2048 y 4096).
- Dos ventanas de contexto conmutables: 2048 y 4096 tokens.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o modo pensamiento: no disponibles.

## Casos de uso

- Demostraciones interactivas de interpretabilidad: cargar el modelo y las lentes en drowse.ai para visualizar y manipular la activación durante la generación, algo posible porque el paquete incluye estadísticas neutras y variedades conceptuales.
- Exploración de direccionamiento de concepts: aplicar perturbaciones en las variedades conceptuales para observar cómo cambian las continuaciones, aprovechando que el motor lee y dirige el modelo en marcha.
- Evaluación de cuantización extrema en navegador: comparar comportamientos con 2048 y 4096 tokens de contexto para medir la degradación de un esquema q4f32 frente al modelo base sin cuantizar.
- Investigación de arquitecturas híbridas con DeltaNet: estudiar cómo un mecanismo DeltaNet de bajo coste (proyecciones mantenidas en float16) se comporta frente a alternativas en una ventana de 4K tokens.
- Prototipado de herramientas en cliente sin servidor: generar texto directamente en el navegador del usuario, con verificación de integridad por SHA-256 gestionada por el catálogo de drowse.ai, sin enviar datos a una API.
- Educación y divulgación: mostrar en una charla o tutorial el ciclo completo de cuantización GPTQ en grupos de 32 con escalas float16 y su efecto en la calidad de un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con exactitud porque no se publica el número de parámetros. El repositorio completo ocupa 0,3 GB, lo que da una cota superior aproximada de memoria para los pesos cuantizados en 4 bits.
- GPU recomendadas: no disponible. El destino principal es WebGPU en navegador; se requiere un navegador con soporte WebGPU y un adaptador gráfico compatible.
- Cabe en GPU consumer: previsiblemente sí dado el tamaño del repositorio (0,3 GB), aunque no hay listado oficial de dispositivos validados.
- Opciones de despliegue: motor melatonin (WebGPU) a través de drowse.ai; vLLM, llama.cpp, Ollama y TGI no están documentados para este formato de artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion en navegador | Rendimiento publicado |
|---|---|---|---|---|---|
| drowse-web-sprout-1.1-btga-bgdn-nano | no disponible | 2048 y 4096 tokens | mixed-artifact-licenses | Sí, vía WebGPU con melatonin | no disponible |
| stdlogits/sprout-1.1 | no disponible | no disponible | no disponible | No consta | no disponible |
| Modelos comparables de otra familia | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoría no está disponible en la información consultada; no se han identificado modelos de referencia documentados con los mismos artefactos de interpretabilidad y ejecución en navegador.

## Limitaciones y advertencias

- Modelo base de completado: no está ajustado para instrucciones ni diálogo, por lo que puede producir continuaciones incoherentes en formatos de conversación.
- Riesgo de alucinación habitual en modelos de completado sin alineación documentada; no hay datos de evaluación que lo cuantifiquen.
- Idiomas soportados no documentados: no se puede asumir un buen comportamiento en castellano ni en otros idiomas.
- Contexto limitado a 2048 o 4096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Parámetros totales desconocidos: dificulta planificar presupuestos de memoria y rendimiento.
- Licencia mixta por componente (`mixed-artifact-licenses`): es obligatorio revisar `LICENSES.md` antes de cualquier uso comercial o redistribución, ya que los pesos, el tokenizador y el paquete de geometría pueden tener condiciones distintas.
- Distribución pensada para drowse.ai: los artefactos se instalan mediante el catálogo de la aplicación, que fija una revisión inmutable y verifica el SHA-256 de cada archivo; usarlos fuera de ese flujo no está documentado.
- Dependencia del repositorio hermano de instrumentos para las lentes R y S: sin él, las funciones de interpretabilidad no están disponibles.
- No se documentan resultados de benchmarks, por lo que no hay evidencia pública de calidad frente a alternativas.
- Estado de adopción nulo en el momento de consulta (0 descargas, 0 valoraciones), lo que implica poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano
- Modelo base: https://huggingface.co/stdlogits/sprout-1.1
- Revisión concreta del modelo base: https://huggingface.co/stdlogits/sprout-1.1/tree/2624abaa9bf644efb3285d2a12ea1a7ce08be4bf
- Repositorio de instrumentos (lentes R y S): https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano-instruments
- Licencias: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano/blob/main/LICENSES.md
- Motor melatonin (WebGPU): https://github.com/stdlogits/melatonin
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Aplicación drowse.ai: https://drowse.ai
