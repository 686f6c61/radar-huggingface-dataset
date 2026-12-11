# nikita-savelyev-cerebras/tiny-random-inkling-small

## Resumen

Tiny random Inkling-Small es un checkpoint multimodal de inicialización aleatoria publicado por el usuario nikita-savelyev-cerebras bajo el identificador `nikita-savelyev-cerebras/tiny-random-inkling-small`. No es un modelo entrenado para inferencia útil: su propósito explícito, según la model card, es servir como banco de pruebas para depurar la carga de modelos, la calibración y la cuantización. Deriva de la arquitectura de `thinkingmachines/Inkling-Small` (revisión `8cc5877b44d343f88b92086aa1fb72897950f06a`), de la que hereda el tokenizador, la plantilla de chat y los ficheros de procesador, pero con pesos generados de nuevo con semilla 0.

El modelo emplea una arquitectura de tipo transformer multimodal con mezcla de expertos (MoE) de dimensiones reducidas: dos capas de texto (una de atención deslizante y otra global), estados ocultos de 32 dimensiones, cuatro expertos enrutados y dos expertos compartidos. Cuenta con 13.792.390 parámetros totales según los safetensors del repositorio, y el tamaño del repo es de aproximadamente 0,1 GB.

Su relevancia es puramente instrumental: permite a desarrolladores que integran el modelo original Inkling-Small en pipelines de transformers, vLLM o herramientas de cuantización validar el flujo completo (carga de pesos, procesado de imagen y texto, enrutado de expertos) sin necesidad de descargar ni ejecutar el modelo completo. La licencia es Apache 2.0, heredada del modelo fuente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE); dos capas de texto (una de atención deslizante y una global), estados ocultos de 32 dimensiones |
| Parametros totales | 13.792.390 |
| Parametros activos | no disponible (cuatro expertos enrutados y dos compartidos, sin cifra de activación publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint está pensado para probar calibración y cuantización, pero no se listan formatos soportados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura reproduce a escala mínima la del modelo `thinkingmachines/Inkling-Small`: un transformer multimodal con mezcla de expertos que combina dos capas de texto, una con atención deslizante y otra con atención global, sobre estados ocultos de 32 dimensiones. El bloque MoE incluye cuatro expertos enrutados y dos expertos compartidos, lo que permite ejercitar el mecanismo de enrutado durante las pruebas de carga y cuantización. Las dimensiones siguen el fixture de prueba `tiny_inkling` del PR #358 del repositorio Cerebras quantization_tool.

No hay entrenamiento: los pesos son de inicialización aleatoria con semilla 0. El tokenizador, la plantilla de chat y los ficheros de procesador se copian del modelo fuente en la revisión indicada, de modo que el preprocesado de texto e imagen es idéntico al del modelo real. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO, porque el checkpoint no ha sido entrenado.

## Capacidades

- No tiene capacidades de inferencia útiles: la model card declara explícitamente que no está entrenado para inferencia productiva.
- Carga y ejecución del pipeline `image-text-to-text` con la librería transformers, útil para validar la integración extremo a extremo.
- Ejercicio del enrutado MoE (cuatro expertos enrutados y dos compartidos) con dimensiones reducidas.
- Pruebas de calibración y cuantización sobre pesos safetensors.
- Validación del tokenizador, la plantilla de chat y el procesador heredados de Inkling-Small.
- Compatibilidad con endpoints según los tags del repositorio (`endpoints_compatible`).
- No dispone de tool calling, razonamiento multietapa, modo thinking ni capacidades multilingües verificables, al carecer de entrenamiento.

## Casos de uso

- Depuración de la carga de modelos: sirve para comprobar que transformers instancia correctamente la clase `inkling_mm_model` y resuelve los ficheros de configuración y pesos sin descargar el modelo completo.
- Pruebas de calibración de cuantización: al ser un checkpoint minúsculo, permite iterar sobre algoritmos de calibración (por ejemplo, los del Cerebras quantization_tool) verificando que el enrutado de expertos y las capas de atención se procesan sin errores antes de aplicar el pipeline al modelo real.
- Validación de pipelines multimodales: se puede alimentar con pares imagen-texto para comprobar que el procesador heredado de Inkling-Small genera tensores con las formas esperadas y que el modelo los acepta.
- Integración continua en proyectos de inferencia: al ocupar 0,1 GB, encaja en tests automatizados de CI que verifican la compatibilidad de versiones de transformers, safetensors y el procesador multimodal.
- Pruebas de plantilla de chat: permite validar el formateo de conversaciones multi-turno con la chat template del modelo fuente sin coste computacional.
- Desarrollo de herramientas de perfilado: al tener solo dos capas y 32 dimensiones ocultas, es adecuado para instrumentar y medir el comportamiento del enrutado MoE y de la atención deslizante frente a la global en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El modelo es de inicialización aleatoria y no está entrenado, por lo que cualquier métrica de calidad sería irrelevante.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (13,8 M de parámetros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con al menos 1 GB de memoria; no requiere A100, H100 ni RTX 4090. Funciona en CPU sin problema.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) y en entornos sin GPU.
- Opciones de despliegue: transformers (librería declarada); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no se publican pesos en GGUF.
- Latencia y throughput: no disponibles; al tratarse de un checkpoint de depuración no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Propósito |
|---|---|---|---|---|
| tiny-random-inkling-small | 13,8 M | no disponible | Apache 2.0 | Depuración de carga y cuantización |
| thinkingmachines/Inkling-Small | no disponible | no disponible | Apache 2.0 | Modelo multimodal completo (fuente) |
| Fixture `tiny_inkling` (QLab PR #358) | no disponible | no disponible | no disponible | Pruebas de cuantización en CI |

No se dispone de datos de rendimiento ni de otros checkpoints aleatorios comparables en la información proporcionada.

## Limitaciones y advertencias

- Los pesos son aleatorios: las salidas no tienen significado y no deben usarse en producción ni para evaluar calidad.
- No ha recibido entrenamiento, por lo que no se pueden evaluar sesgos, alucinaciones ni comportamiento lingüístico.
- La longitud de contexto y los idiomas soportados no están documentados; dependen del modelo fuente y no se confirman en esta ficha.
- Aunque la licencia es Apache 2.0, su uso comercial carece de sentido práctico al no ser un modelo funcional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creación indicada (2026-12-11) es futura respecto a la información habitual de Hugging Face; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/nikita-savelyev-cerebras/tiny-random-inkling-small
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-Small
- PR de referencia (Cerebras quantization_tool): https://github.com/Cerebras/quantization_tool/pull/358
