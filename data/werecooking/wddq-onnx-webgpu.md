# WeReCooking/WDDQ-ONNX-WebGPU

## Resumen

WDDQ-ONNX-WebGPU es un paquete de inferencia empaquetado y cuantizado del modelo WDDQ original de PLAN-Lab, convertido a formato ONNX para su ejecución en navegador mediante WebGPU. El modelo subyacente es un sistema de image-to-video (generación de vídeo a partir de una imagen) desarrollado por Jerry Xiong, Ying Shen e Ismini Lourentzou. Este paquete concreto lo publica el usuario WeReCooking y su función es exclusivamente servir como prueba pública de descarga e inferencia en el navegador.

El paquete contiene 33 componentes con 582.136.576 bytes de pesos empaquetados y 38.879.911 bytes de topología de grafo comprimida, sumando 621.016.487 bytes sin metadatos. Aplica cuantización mixta Q4 solo a determinadas matrices de pesos, manteniendo el resto de tensores en su precisión requerida. No es un modelo destilado y no altera el número de pasos del solver necesarios para la generación.

La relevancia de este artefacto es que demuestra la viabilidad de ejecutar un modelo de generación de vídeo en el navegador mediante WebGPU y ONNX Runtime Web, sin depender de infraestructura de servidor. No obstante, se trata de una prueba pública de descarga sin licencia verificada ni concesión de derechos, por lo que no es apta para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base WDDQ de PLAN-Lab; sistema image-to-video) |
| Parametros totales | no disponible (pesos empaquetados: 582.136.576 bytes en cuantización mixta Q4) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mixta Q4 sobre matrices seleccionadas; resto de tensores en su precisión requerida |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que no se ha verificado licencia de redistribución upstream y no concede licencia) |
| Formato de pesos | ONNX (model.onnx + weights.bin), grafos comprimidos en .gz, manifest.json y SHA256SUMS |
| Tamano del repo | 0,6 GB |
| Componentes | 33 |
| Pipeline | image-to-video |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base WDDQ en la documentación proporcionada. La model card del paquete indica que se trata de una conversión del checkpoint original de PLAN-Lab, usando el diseño de "stateful play" del fork de tiempo real de Shandelier. El paquete no incluye información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO.

La innovación técnica destacable de este artefacto es el empaquetado para inferencia en navegador: los 33 componentes se distribuyen como grafos ONNX comprimidos con pesos externos, y el manifest.json mapea cada componente y registra las revisiones de origen. Para ONNX Runtime, se descomprime model.onnx.gz junto a weights.bin; para ONNX Runtime Web, se descomprimen los bytes del grafo y se suministra la entrada de datos externos correspondiente. La cuantización mixta Q4 reduce el tamaño de determinadas matrices sin alterar los pasos del solver.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (image-to-video).
- Inferencia en navegador mediante WebGPU y ONNX Runtime Web.
- Ejecución con pesos cuantizados en Q4 mixto para reducir requisitos de memoria.
- Empaquetado en componentes independientes con verificación de integridad mediante SHA256SUMS.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documentan modos especiales como thinking mode, visión adicional o audio.

## Casos de uso

- Prueba de descarga e inferencia en navegador: el propio autor mantiene un Space público (WDDQ-WebGPU) que usa este paquete para verificar la descarga y la ejecución del modelo en WebGPU, lo que sirve como banco de pruebas de la viabilidad del despliegue cliente.
- Demostración técnica de generación de vídeo en cliente: permite mostrar a desarrolladores cómo un modelo image-to-video puede ejecutarse sin servidor, útil para prototipos de experiencias interactivas en web.
- Evaluación de cuantización mixta Q4: investigadores pueden comparar la calidad de salida del paquete cuantizado frente al checkpoint original para medir el impacto de la cuantización en la generación de vídeo.
- Integración en aplicaciones web experimentales: desarrolladores pueden incorporar el paquete en demos de navegador que transformen una imagen estática en una secuencia de vídeo, siempre que respeten las restricciones de licencia.
- Investigación sobre despliegue de modelos generativos en el borde: el empaquetado ONNX con pesos externos y grafos comprimidos sirve como referencia para estudios de eficiencia en inferencia cliente.
- Verificación de pipelines de conversión ONNX: el manifest y las sumas SHA256 permiten auditar la reproducibilidad de la conversión desde el checkpoint original y validar herramientas de conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete pesa 0,6 GB en cuantización mixta Q4, por lo que la memoria necesaria en GPU será del orden de ese tamaño más los tensores no cuantizados y el estado de inferencia, aunque no se especifica.
- GPU recomendadas: no disponible; al ejecutarse en navegador mediante WebGPU, depende de la GPU del cliente y del soporte de WebGPU del navegador.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del paquete, pero no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime (escritorio/servidor) y ONNX Runtime Web con WebGPU (navegador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de image-to-video que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no verificada: el autor indica explícitamente que no se ha verificado la licencia de redistribución upstream y que no se concede licencia alguna; la disponibilidad pública para pruebas no constituye una concesión de derechos.
- Uso comercial no permitido o incierto: al no existir concesión de licencia, no debe usarse en producción ni en entornos comerciales sin aclarar los derechos con los autores originales.
- Modelo base de terceros: los derechos del checkpoint y la arquitectura pertenecen a Jerry Xiong, Ying Shen e Ismini Lourentzou; este paquete es una conversión no oficial.
- Sin información sobre sesgos, alucinación o limitaciones de idioma: la model card no documenta ninguno de estos aspectos.
- Dependencia de WebGPU: la ejecución en navegador requiere soporte de WebGPU, lo que limita la compatibilidad a navegadores y sistemas actualizados.
- No es un modelo destilado: mantiene los pasos del solver originales, por lo que el coste computacional de generación no se reduce respecto al modelo base.
- Paquete de prueba: se describe como "public test", sin garantías de estabilidad, soporte ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/WeReCooking/WDDQ-ONNX-WebGPU
- Modelo base: https://huggingface.co/PLAN-Lab/WDDQ
- Checkpoint original (revisión): https://huggingface.co/PLAN-Lab/WDDQ/tree/7bf7c988f4d7335b033356386fbf1f158072862e
- Fork de tiempo real: https://github.com/Shandelier/WDDQ/tree/b1fa2c25df602fe840c71dfe1a94576faf5a7274
- Space de prueba: https://huggingface.co/spaces/WeReCooking/WDDQ-WebGPU
