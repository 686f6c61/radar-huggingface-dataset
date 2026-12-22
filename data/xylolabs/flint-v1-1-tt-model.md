# Xylolabs/flint-v1.1-tt-model

## Resumen

`flint-v1.1-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo de lenguaje `RecursiveSI/flint-v1.1` sobre hardware Tenstorrent Blackhole, concretamente en una tarjeta P150 con un único chip. No se trata de un modelo entrenado desde cero, sino de una distribución lista para servir que incluye scripts, manifiesto y pesos cuantizados en formato `bfp4` (block floating point de 4 bits), con un servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es la puesta en marcha de un LLM en aceleradores Tenstorrent: el bundle encapsula la gestión de pesos, la compilación de kernels TT-NN y el servido mediante `tensix-runner` sobre `ttnn==0.83.0`, de modo que el usuario solo necesita ejecutar `tt-model pull` y `tt-model serve`. Es relevante ahora porque facilita la evaluación de modelos abiertos en silicio alternativo a GPU, un nicho en crecimiento para despliegues de inferencia con restricciones de suministro o de coste energético.

La información pública disponible es escasa: la model card no detalla arquitectura, número de parámetros, contexto de entrenamiento ni idiomas del modelo base. Los únicos datos operativos son el tamaño de los pesos empaquetados (23,33 GB en `bfp4-packed/`) y el límite de longitud de contexto configurado en el servidor (`max_model_len = 4224`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `RecursiveSI/flint-v1.1`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (límite configurado en el servidor, `max_model_len`) |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits, empaquetado en `bfp4-packed/`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle); pesos sujetos a la licencia de `RecursiveSI/flint-v1.1`, también Apache-2.0 |
| Formato de pesos | bfp4-packed (23,33 GB), cargados desde `Xylolabs/flint-v1.1-Tenstorrent-Tensix` (revisión `026ef7f01e34`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base `RecursiveSI/flint-v1.1`: no se indica si es un transformer denso, un MoE o una arquitectura híbrida, ni se detallan el número de capas, la dimensión de los estados ocultos o el mecanismo de atención. Tampoco hay información sobre el corpus de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo que sí documenta el bundle es la capa de ejecución: los pesos se almacenan en formato `bfp4` empaquetado y se ejecutan mediante `tensix-runner` sobre `ttnn==0.83.0`, con compilación previa de kernels TT-NN para el chip Blackhole P150. El servidor expone una interfaz HTTP compatible con OpenAI, con `max_num_seqs = 1` (una sola petición concurrente) y `max_model_len = 4224`. La compilación de kernels tiene un coste de arranque significativo: 12 minutos en el primer lanzamiento sobre 4 núcleos de un Ryzen 9 9950X, y 3 minutos en lanzamientos posteriores.

## Capacidades

- Generación de texto en modo `text-generation`, servida a través de una API HTTP compatible con OpenAI.
- Soporte de tool calling: la model card incluye el comando de verificación `tt-model check --tools`, lo que indica que el bundle contempla el uso de herramientas, aunque no se detalla el formato exacto.
- Ejecución en hardware Tenstorrent Blackhole P150 mediante `tensix-runner` y `ttnn==0.83.0`.
- Gestión del ciclo de vida del modelo con `tt-model` (pull, serve, check, stop), incluyendo descarga de pesos con `--with-weights`.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de modelos abiertos en silicio Tenstorrent: el bundle permite medir el rendimiento real de `flint-v1.1` en una P150 sin tener que portar manualmente los pesos ni escribir kernels TT-NN, gracias a que `tensix-runner` ya resuelve la ejecución sobre `ttnn==0.83.0`.
- Prototipado de servicios compatibles con OpenAI en entornos sin GPU: al exponer un servidor HTTP con la API de OpenAI en el puerto 20000, se puede conectar un cliente existente (por ejemplo, un SDK de OpenAI o un framework de agentes) cambiando únicamente la URL base.
- Inferencia de un solo usuario con contexto moderado: con `max_num_seqs = 1` y `max_model_len = 4224`, el caso natural es un asistente personal o una herramienta interna de un solo flujo, donde la ventana de 4224 tokens cubre conversaciones cortas o documentos breves.
- Pruebas de tool calling en pipelines de agentes: el comando `tt-model check --tools` permite validar rápidamente que el modelo emite llamadas a funciones correctamente antes de integrarlo en un flujo de agente de un solo paso.
- Banco de pruebas para investigación en cuantización bfp4: al estar los pesos en `bfp4-packed/`, el bundle sirve para estudiar la pérdida de calidad de la cuantización de 4 bits frente a los pesos originales de `RecursiveSI/flint-v1.1`.
- Despliegue en entornos con restricciones de suministro de GPU: una P150 con un solo chip Blackhole ofrece una alternativa de hardware para servir un LLM pequeño o mediano cuando no hay acceso a A100, H100 o RTX 4090.
- Validación de la cadena de herramientas `tt-model-manager`: útil para equipos que quieran estandarizar el despliegue de modelos en Tenstorrent con los mismos comandos (`pull`, `serve`, `check`, `stop`) que usarían en otros backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la página de `Xylolabs/flint-v1.1-Tenstorrent-Tensix` para consultar mediciones de rendimiento e informes de precisión, pero esos datos no aparecen en el material proporcionado.

Los únicos datos de rendimiento documentados son los tiempos de arranque: 12 minutos en el primer lanzamiento (compilación de kernels TT-NN) y 3 minutos en lanzamientos posteriores, medidos sobre 4 núcleos de un Ryzen 9 9950X.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo se ejecuta en memoria del chip Tenstorrent Blackhole P150. Los pesos en `bfp4-packed/` ocupan 23,33 GB.
- GPU recomendadas: no aplica; el bundle está diseñado específicamente para una tarjeta Tenstorrent Blackhole P150 (1 chip Blackhole). No se documenta soporte para GPU NVIDIA o AMD en esta distribución.
- Compatibilidad con GPU de consumo: no disponible; el bundle no está pensado para RTX 4090 ni similares.
- Requisitos de sistema: Linux x86_64, Blackhole P150, TT-KMD >= 2.11 y `tt-model-manager`. El script `install.sh` provisiona SFPI `7.96.0` en el entorno virtual del bundle si es necesario.
- Opciones de despliegue: `tt-model` (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) sobre `tensix-runner` y `ttnn==0.83.0`, con servidor HTTP compatible con OpenAI en el puerto 20000. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, aunque la etiqueta `vllm` aparece en los tags del repositorio.
- Latencia y throughput: no disponibles. La model card solo indica `max_num_seqs = 1` y `max_model_len = 4224`, sin cifras de tokens por segundo.
- Tiempo de arranque: 12 minutos la primera vez (compilación de kernels TT-NN) y 3 minutos en lanzamientos posteriores, sobre 4 núcleos de un Ryzen 9 9950X.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de arquitectura, parámetros ni benchmarks del modelo base `RecursiveSI/flint-v1.1`, por lo que no es posible construir una comparativa rigurosa con alternativas de la misma categoría. La única comparación posible es de tipo operativo: este bundle frente a un despliegue directo de `RecursiveSI/flint-v1.1` en GPU, donde el bundle aporta la integración con Tenstorrent y la cuantización bfp4, pero impone un límite de una petición concurrente y una ventana de 4224 tokens.

## Limitaciones y advertencias

- Servidor de una sola petición: `max_num_seqs = 1` impide atender peticiones concurrentes; no es adecuado para producción con varios usuarios simultáneos.
- Ventana de contexto corta: `max_model_len = 4224` tokens limita conversaciones largas, documentos extensos y razonamiento multi-paso con mucho historial.
- Arranque lento: la primera ejecución requiere 12 minutos de compilación de kernels TT-NN; en producción esto obliga a mantener el servicio caliente o a precompilar.
- Dependencia de hardware específico: requiere Linux x86_64, una tarjeta Blackhole P150 y TT-KMD >= 2.11; no hay ruta de ejecución documentada en GPU convencional.
- Información del modelo base ausente: no se conocen arquitectura, parámetros, idiomas ni datos de entrenamiento de `RecursiveSI/flint-v1.1`, lo que dificulta evaluar sesgos, riesgo de alucinación y calidad esperada.
- Riesgo de alucinación: no evaluado en la información disponible; al no haber benchmarks publicados en este bundle, no se puede acotar.
- Sesgos conocidos: no disponibles.
- Licencia: los scripts y el manifiesto del bundle son Apache-2.0, y los pesos siguen la licencia Apache-2.0 de `RecursiveSI/flint-v1.1`. Apache-2.0 permite uso comercial, pero conviene verificar los términos del modelo base antes de desplegarlo en producción.
- Marcas registradas: el proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Madurez del repositorio: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto reciente y sin validación comunitaria amplia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/flint-v1.1-tt-model
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Pesos cuantizados: https://huggingface.co/Xylolabs/flint-v1.1-Tenstorrent-Tensix
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
