# White-Wolf13/Raon-1-mini-APEX-GGUF

## Resumen

Raon-1-mini-APEX-GGUF es una coleccion de cuantizaciones GGUF del modelo KRAFTON/Raon-1-mini, un transformer de mezcla de expertos (MoE) dispersa de 28.783 millones de parametros totales y aproximadamente 4.300 millones de parametros activos por token. Lo publica White-Wolf13 bajo licencia Apache-2.0 y esta pensado para ejecutarse en llama.cpp, incluyendo despliegues hibridos que reparten expertos a RAM del sistema. El modelo base lo desarrolla KRAFTON y emplea una arquitectura propia denominada `raon1`.

La relevancia de esta publicacion esta en el enfoque de cuantizacion: en lugar de una rejilla uniforme de bits, cada build aplica un perfil de precision por tensor ajustado a mano y guiado por una importance matrix, calibrada sobre un corpus predominantemente en ingles con algo de polaco. El autor documenta que Raon-1-mini es sensible a la cuantizacion, por lo que la suite mantiene una precision media alta (4,78-8,16 BPW) en lugar de minimizar el tamano de fichero.

El modelo base incorpora una pila de atencion hibrida con 18 capas de Raon Delta Attention (RDA) y 7 capas MLA con compuertas, un diseno residual multi-hyper-connection de 4 flujos (Raon-mHC), activaciones SiTU-GLU, vocabulario de 260.000 tokens y una ventana de contexto nativa de 262.144 tokens. La coleccion ofrece seis builds entre 16,01 GiB y 27,37 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa `raon1`: 24 capas MoE con 128 expertos enrutados (top-6 activos) mas un experto compartido; atencion hibrida de 18 capas RDA y 7 capas MLA con compuertas; residual Raon-mHC de 4 flujos; activaciones SiTU-GLU |
| Parametros totales | 28.783.218.602 (~28,8B) |
| Parametros activos | ~4,3B por token |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | GGUF con perfiles APEX-I por tensor: PRO (8,16 BPW), QUALITY (7,53 BPW), BALANCED (6,79 BPW), COMPACT (6,20 BPW), MINI (5,05 BPW), NANO (4,78 BPW) |
| Idiomas soportados | Ingles, multilingue, polaco |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE dispersa con 24 capas de mezcla de expertos, cada una con 128 expertos enrutados y activacion top-6, mas un experto compartido. La pila de atencion es hibrida: 18 capas usan Raon Delta Attention (RDA), con compuertas de borrado/escritura y decaimiento, y 7 capas emplean MLA con compuertas. El diseno residual Raon-mHC de 4 flujos y las activaciones SiTU-GLU completan la arquitectura. Los expertos enrutados concentran aproximadamente el 89 % de la masa de pesos, lo que hace muy eficaz el offloading de expertos a RAM.

Esta publicacion no entrena ni modifica el modelo base: cada build es una unica pasada de cuantizacion desde un master en BF16 convertido desde el checkpoint oficial MXFP8. La calibracion usa una importance matrix calculada sobre un corpus propio predominantemente en ingles con presencia de polaco, renderizado con la plantilla de chat oficial. Los routers MoE, los tensores de funcion/control de mHC y la dinamica RDA (compuertas de borrado/escritura, decaimiento) se mantienen en BF16 o precision completa en todos los builds. Los expertos enrutados quedan entre 4,25 y 8,5 bpw y la masa de atencion/tronco entre 5,5 y 16 bpw.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de pensamiento controlable mediante el conmutador `enable_thinking` de la plantilla de chat.
- Capacidad multilingue declarada para ingles, polaco y otros idiomas.
- Contexto nativo de 262.144 tokens, adecuado para documentos largos y conversaciones multi-turno extensas.
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la model card de esta cuantizacion).
- Razonamiento multi-paso y uso como agente, segun las capacidades del modelo base.
- Ejecucion eficiente en CPU/GPU mixta gracias a la estructura MoE con offloading de expertos.
- Plantilla de chat embebida en los metadatos del GGUF, aplicada automaticamente por llama.cpp.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24-32 GB: el build BALANCED o COMPACT cabe en 24 GB de VRAM con contexto moderado, permitiendo un asistente privado sin dependencia de la nube.
- Reparto hibrido en GPU de 12-16 GB: con `-ot "exps=CPU"` se mantienen tronco y atencion en GPU y los expertos en RAM, habilitando inferencia de un modelo de ~28,8B en hardware de consumo.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite analizar contratos, informes o bases de codigo extensas en una sola pasada sin trocear el contexto.
- Razonamiento asistido con traza: el conmutador `enable_thinking` permite activar o desactivar el modo de razonamiento segun la tarea, reduciendo latencia en consultas simples.
- Atencion al cliente multilingue: el soporte de ingles, polaco y otros idiomas, junto con el contexto largo, permite gestionar conversaciones multi-turno con historial extenso.
- Pipelines de generacion de codigo y agentes: la integracion con llama.cpp y el soporte de tool calling permiten montar asistentes de codigo o agentes automatizados en infraestructura propia.
- Experimentacion e investigacion: los seis niveles de cuantizacion permiten estudiar la degradacion de calidad frente a precision en un modelo MoE hibrido con atencion RDA/MLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun build (tamano de fichero, sin contar KV cache):
  - PRO: 27,37 GiB, requiere 32 GB de VRAM para GPU completa.
  - QUALITY: 25,25 GiB, 32 GB de VRAM o 24 GB con offloading de expertos.
  - BALANCED: 22,76 GiB, 24 GB de VRAM con contexto modesto o reparto hibrido.
  - COMPACT: 20,76 GiB, 24 GB de VRAM o reparto hibrido en tarjetas menores.
  - MINI: 16,91 GiB, reparto hibrido en GPU de 16 GB; cabe entero en 24 GB.
  - NANO: 16,01 GiB, reparto hibrido en GPU de 16 GB; build mas pequeno.
- GPU recomendadas: RTX 4090 (24 GB) para BALANCED/COMPACT; A100 40 GB o H100 para PRO/QUALITY con contexto amplio; GPUs de 12-16 GB (RTX 4070 Ti, 4080) en modo hibrido con expertos en RAM.
- Cabe en GPU de consumo: si, desde 16 GB con reparto hibrido y desde 24 GB en configuracion completa para los builds menores.
- Opciones de despliegue: llama.cpp (requiere build reciente con soporte `raon1`); los GGUFs oficiales de KRAFTON requieren el fork del fabricante por sus tensores de control de esfuerzo de razonamiento. No se documenta soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El reparto hibrido con expertos en RAM reduce el ancho de banda efectivo y por tanto el throughput frente a la ejecucion completa en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada que permitan una comparativa rigurosa con alternativas de la misma categoria. A continuacion se indican unicamente los datos estructurales conocidos del modelo base frente a la ausencia de datos de rendimiento:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Raon-1-mini (esta cuantizacion) | 28,8B | ~4,3B | 262.144 | Apache-2.0 | no disponible |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sensibilidad a la cuantizacion: el autor documenta degradacion de calidad cuando las rutas sensibles bajan de aproximadamente 5,5-6,5 bits por peso; los builds NANO y MINI son los mas expuestos.
- Corpus de calibracion predominantemente en ingles con algo de polaco: el rendimiento en castellano u otros idiomas puede degradarse respecto al modelo en BF16.
- Requiere un build reciente de llama.cpp con soporte de la arquitectura `raon1`; versiones antiguas no cargaran los ficheros.
- Los GGUFs oficiales de KRAFTON incluyen tensores adicionales de control de esfuerzo de razonamiento y necesitan el fork del fabricante; estos builds siguen el layout upstream y no los incorporan.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de fidelidad en la informacion disponible.
- Sesgos: no se documentan analisis de sesgo en la model card de esta cuantizacion.
- Licencia Apache-2.0 en modelo base y cuantizacion, lo que permite uso comercial, pero conviene verificar los terminos del modelo base KRAFTON/Raon-1-mini por si hubiera condiciones adicionales no reflejadas aqui.
- No se documentan limites especificos de contexto efectivo ni de idioma mas alla de los declarados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/White-Wolf13/Raon-1-mini-APEX-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Metodologia de cuantizacion apex-quant: https://github.com/mudler/apex-quant
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
