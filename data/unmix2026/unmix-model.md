# UnMix2026/unmix-model

## Resumen

UnMix2026/unmix-model es un repositorio de artefactos ONNX que empaqueta dos modelos de separacion de fuentes musicales (demixing) de terceros, utilizados por la aplicacion web Unmix (https://play.unmix.workers.dev), descrita por su autor como una app de practica gratuita y no comercial. El repositorio no contiene pesos entrenados por el autor: son copias sin modificar de las exportaciones ONNX del proyecto unblend (Ryan5453/unblend), que a su vez derivan de dos arquitecturas conocidas de la comunidad de separacion de audio: HTDemucs 6-stem (Meta) y BS-RoFormer SW.

El interes practico del repositorio es acotado: sirve como distribucion ligera (0,4 GB en total) de modelos ONNX en fp16 listos para inferencia en entornos web o edge, sin necesidad de convertir pesos desde PyTorch. No es un modelo de lenguaje ni un modelo fundacional generativo, por lo que las secciones habituales de esta ficha (contexto, parametros activos, tool calling, benchmarks de LLM) no aplican o no estan disponibles.

La relevancia actual es limitada fuera del ecosistema de Unmix: al tratarse de una redistribucion con licencia "other" y sin documentacion tecnica propia, cualquier uso en produccion exige verificar por separado las licencias originales de HTDemucs y BS-RoFormer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos de separacion de audio: HTDemucs 6-stem (hibrido transformer + U-Net sobre espectrogramas) y BS-RoFormer SW (transformer con atencion por bandas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | fp16 (exportaciones ONNX en precision media) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other (terminos de las releases originales; derechos retenidos por los autores originales) |
| Formato de pesos | ONNX (htdemucs_6s_fp16.onnx, bs_roformer_sw_fp16.onnx) |

## Arquitectura y entrenamiento

El repositorio contiene dos exportaciones ONNX en fp16. La primera, `htdemucs_6s_fp16.onnx`, corresponde a HTDemucs en su variante de 6 stems (Meta), una arquitectura hibrida que combina un encoder/decoder de tipo U-Net sobre representaciones tiempo-frecuencia con bloques de atencion tipo transformer para modelar dependencias temporales largas. La segunda, `bs_roformer_sw_fp16.onnx`, corresponde a BS-RoFormer SW, un transformer con atencion por bandas (band-split) disenado especificamente para separacion musical, con ventana deslizante (sliding window) para procesar pistas largas.

El autor no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni procesos de ajuste (RLHF, DPO u otros). Ambos archivos son copias sin modificar de las exportaciones ONNX publicadas en el proyecto unblend (https://huggingface.co/Ryan5453/unblend), por lo que cualquier detalle de entrenamiento debe consultarse en las releases originales de HTDemucs y BS-RoFormer, no en este repositorio.

## Capacidades

- Separacion de fuentes musicales en 6 stems mediante HTDemucs 6-stem (voz, bateria, bajo, guitarra, piano y otros, segun la configuracion estandar de 6 stems).
- Separacion de alta calidad mediante BS-RoFormer SW, orientado a stems vocales e instrumentales con ventana deslizante para pistas de larga duracion.
- Inferencia en formato ONNX fp16, apta para ejecucion en CPU, GPU o entornos edge con runtime ONNX.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.
- No se documentan capacidades adicionales como modo thinking, audio generativo o transcripcion.

## Casos de uso

- Practica musical en navegador: la app Unmix usa estos ONNX para separar una cancion en stems y permitir al usuario practicar su instrumento sobre la pista aislada, con coste de inferencia bajo gracias a fp16 y a la ejecucion ONNX.
- Karaoke y eliminacion de voz: el stem vocal de HTDemucs 6-stem o de BS-RoFormer SW permite generar versiones instrumentales para uso personal o educativo.
- Remezclas y produccion amateur: extraer bateria, bajo o guitarra para reutilizarlos en maquetas, con la ventaja de disponer de dos modelos complementarios (uno mas rapido, otro de mayor fidelidad).
- Investigacion en separacion de audio: el repositorio sirve como punto de partida para comparar HTDemucs y BS-RoFormer en un mismo pipeline ONNX sin tener que exportar pesos desde PyTorch.
- Prototipado de aplicaciones web de audio: los archivos ONNX fp16 (0,4 GB en total) se pueden cargar en el navegador o en un worker edge, lo que facilita demos sin backend GPU.
- Evaluacion de licencias y trazabilidad: util para equipos que necesitan auditar de donde provienen los pesos antes de integrarlos en un producto, ya que el repositorio declara explicitamente su origen en unblend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,4 GB en fp16, por lo que la huella de pesos es del orden de cientos de MB, aunque el consumo real depende de la longitud de la pista y del runtime ONNX.
- GPU recomendadas: no disponible. Al ser modelos ONNX fp16, pueden ejecutarse en GPU consumer (por ejemplo, RTX 3060 o superiores) y tambien en CPU, aunque no se documentan cifras concretas.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del repositorio (0,4 GB), aunque no hay confirmacion del autor.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), entornos edge compatibles con ONNX (por ejemplo, Cloudflare Workers segun la URL de la app), y cualquier runtime que soporte los operadores de los modelos exportados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnMix2026/unmix-model | Paquete ONNX de 2 modelos de demixing | no disponible | no aplica | other (terminos originales) | Hugging Face, 0 descargas |
| Ryan5453/unblend | Exportaciones ONNX originales de los mismos modelos | no disponible | no aplica | segun release original | Hugging Face |
| HTDemucs 6-stem (Meta) | Modelo de separacion musical | no disponible | no aplica | licencia de Meta (verificar) | Release oficial de Meta |
| BS-RoFormer SW | Modelo de separacion musical | no disponible | no aplica | segun autores originales | Repositorios de la comunidad |

La comparativa se limita a modelos de la misma tarea (separacion de fuentes musicales). No se dispone de datos de rendimiento (SDR, SI-SNR) en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio no es un modelo original: son copias sin modificar de exportaciones de terceros, por lo que el autor de UnMix2026 no ofrece garantias tecnicas ni soporte.
- La licencia "other" remite a los terminos de las releases originales; el uso comercial exige verificar por separado las condiciones de HTDemucs (Meta) y BS-RoFormer SW.
- La model card describe la app Unmix como "free, non-commercial practice app", lo que sugiere un uso previsto no comercial, aunque no se detallan restricciones legales concretas.
- No hay informacion sobre sesgos, calidad por genero musical, idioma de las voces ni comportamiento en pistas largas.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si existe riesgo de artefactos de separacion (sangrado entre stems) propio de los modelos de demixing.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas: la trazabilidad y el mantenimiento son inciertos.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnMix2026/unmix-model
- Proyecto original de exportaciones ONNX: https://huggingface.co/Ryan5453/unblend
- Aplicacion Unmix: https://play.unmix.workers.dev
