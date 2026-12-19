# ppphhh26/PH-SR-Studio

## Resumen

PH-SR Studio es un paquete de pesos derivados de LTX-2.x, el modelo de generacion de video de Lightricks Ltd., modificado y empaquetado por el usuario ppphhh26 para su uso en una aplicacion de escritorio concreta llamada PH-SR Studio en Windows. El repositorio de Hugging Face (19,8 GB) no contiene un modelo independiente, sino un conjunto de ficheros especificos del pipeline de restauracion de video de Studio: un backbone de video LTX-2.x modificado con un acelerador de dos pasos fusionado, un VAE para Windows Studio, un VAE convolucional para un ejemplo de ComfyUI, dos adaptadores (Free y Preview) y un paquete de adaptador cifrado (Studio.dsm).

La relevancia de esta ficha es limitada para el publico general: no se trata de un modelo nuevo con arquitectura propia, sino de derivados empaquetados de un modelo existente (LTX-2.x) con fines de restauracion de video. No hay informacion publicada sobre parametros, contexto, benchmarks ni idiomas, y la licencia resultante (LTX-2.x Community License) impone restricciones comerciales relevantes que conviene revisar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivado de LTX-2.x (backbone de video transformer, segun la model card); no se detalla la arquitectura interna |
| Parametros totales | No disponible (el nombre de fichero ComfyUI/ltx-2-3-22b-VAE sugiere una variante de 22B en LTX-2.3, pero no se confirma para el modelo principal) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | ltx-2.x-community (LTX-2.x Community License Agreement) |
| Formato de pesos | safetensors y un paquete cifrado propietario (.dsm) |

## Arquitectura y entrenamiento

La model card indica que Base.safetensors contiene un backbone de video LTX-2.x modificado con un acelerador de dos pasos fusionado y con acondicionamiento precomputado fijo requerido. Video.safetensors es el VAE de Windows Studio y ComfyUI/ltx-2-3-22b-VAE.safetensors es un VAE convolucional destinado unicamente al ejemplo de ComfyUI. Free.safetensors es un adaptador de restauracion gratuito modificado para Studio, y Preview.safetensors es un adaptador de prueba con una marca de agua de "Test Mode" aprendida, tambien modificado para Studio. Studio.dsm es un paquete de adaptador cifrado cuya descarga no concede activacion de dispositivo.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni innovaciones tecnicas adicionales mas alla de la mencion del acelerador de dos pasos fusionado y del acondicionamiento precomputado. Tampoco se detalla el proceso de modificacion aplicado por el autor sobre los pesos originales de LTX-2.x.

## Capacidades

- Restauracion de video en el pipeline de PH-SR Studio para Windows, segun la model card.
- Generacion o procesado de video a traves del backbone LTX-2.x modificado (capacidad inferida por el origen del modelo, no detallada en la model card).
- Uso de adaptadores intercambiables: Free (restauracion gratuita) y Preview (modo de prueba con marca de agua aprendida).
- Integracion con ComfyUI mediante el VAE convolucional ltx-2-3-22b-VAE.safetensors incluido para el ejemplo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Restauracion de video en Windows con PH-SR Studio: el paquete esta disenado para ser descargado con el descargador integrado de Studio y utilizado en su pipeline de restauracion de video, con Base.safetensors como backbone y Video.safetensors como VAE.
- Procesado por lotes de material de archivo: el adaptador Free.safetensors permite restauracion sin marca de agua, adecuado para digitalizacion de video historico o de baja calidad en flujos internos.
- Evaluacion previa a licencia comercial: el adaptador Preview.safetensors incorpora una marca de agua de Test Mode aprendida, util para probar el pipeline antes de adquirir una licencia comercial de Lightricks.
- Experimentacion en ComfyUI: el VAE convolucional ltx-2-3-22b-VAE.safetensors permite reproducir el ejemplo de ComfyUI incluido en el repositorio para integraciones personalizadas.
- Investigacion sobre adaptadores de restauracion: los ficheros Free y Preview son adaptadores modificados que pueden servir como punto de partida para estudiar tecnicas de restauracion de video sobre LTX-2.x.
- Flujos de trabajo con activacion de dispositivo: Studio.dsm esta pensado para entornos con activacion de dispositivo gestionada por Studio, no para despliegues abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 19,8 GB, lo que da una cota inferior aproximada del espacio en disco necesario, pero no de la VRAM.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PH-SR Studio en Windows con su descargador integrado; ejemplo de ComfyUI mediante el VAE incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PH-SR Studio | No disponible | No disponible | No disponible | ltx-2.x-community | Hugging Face (ppphhh26/PH-SR-Studio) |
| LTX-2.x (Lightricks) | No disponible en esta ficha | No disponible | No disponible | LTX-2.x Community License | Modelo original de Lightricks |
| Otros modelos de restauracion de video | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia restrictiva: la LTX-2.x Community License Agreement, incluidas la Seccion 4 y el Anexo A, rige el uso y la redistribucion. Las entidades comerciales definidas en el acuerdo deben obtener una licencia de pago separada de Lightricks antes del uso, salvo en los supuestos de la Seccion 2.2.
- El paquete Studio.dsm esta cifrado y su descarga no concede activacion de dispositivo; sin activacion, ese componente no es utilizable.
- El adaptador Preview.safetensors incorpora una marca de agua de Test Mode aprendida, por lo que su salida no es apta para produccion sin la licencia o el modo correspondiente.
- Los ficheros son especificos del pipeline de PH-SR Studio en Windows; no se documenta su uso fuera de ese entorno salvo el ejemplo de ComfyUI.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura de idiomas ni limitaciones de contexto.
- Al ser derivados modificados de LTX-2.x, cualquier garantia o soporte depende del autor del empaquetado y de Lightricks como titular original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ppphhh26/PH-SR-Studio
- Licencia (referenciada en la model card): LICENSE dentro del repositorio de Hugging Face
- Modelo original LTX-2.x de Lightricks Ltd.: no se proporciona enlace en la informacion disponible
