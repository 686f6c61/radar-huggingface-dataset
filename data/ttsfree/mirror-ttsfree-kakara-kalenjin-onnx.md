# ttsfree/mirror-ttsfree-kakara-kalenjin-onnx

## Resumen

`ttsfree/mirror-ttsfree-kakara-kalenjin-onnx` es un espejo de los ficheros de inferencia que el proyecto TTSFree4U descarga del repositorio original `ttsfree/kakara-kalenjin-onnx`. Se trata de una conversion a ONNX con cuantizacion int8 solo de pesos (DequantizeLinear por tensor, grafo de computo en fp32 sin modificar) de `KalenjinAI/kakara`, un ajuste fino de Kokoro-82M orientado a la sintesis de voz en idioma kalenjin.

El modelo no es un modelo de lenguaje generalista, sino un sistema text-to-speech (TTS) de 82 millones de parametros basado en la arquitectura de Kokoro-82M de hexgrad. El espejo existe para que las voces del navegador sigan funcionando si el repositorio de origen cambia de ubicacion o desaparece, y para fijar una revision concreta verificada por SHA-256.

Es relevante porque permite ejecutar sintesis de voz en kalenjin directamente en CPU o WASM dentro del navegador, sin depender de un servidor de inferencia. El repositorio ocupa aproximadamente 0,1 GB e incluye un unico fichero `kakara-w8.onnx` de 82.449.404 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (modelo TTS neuronal, ajuste fino para kalenjin) |
| Parametros totales | 82 millones (heredados de Kokoro-82M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 solo de pesos (grafo de computo fp32); grafo fp32 original en WebGPU |
| Idiomas soportados | kalenjin (voces Kakara); lexico de cambio de codigo al ingles derivado de misaki |
| Licencia | Apache-2.0 (la model card advierte que los derechos del dataset ANV estan sin verificar) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo subyacente es un ajuste fino de Kokoro-82M (hexgrad, licencia Apache-2.0) para kalenjin, entrenado sobre datos ANV Kalenjin. La model card de Kakara declara CC BY 4.0 para esos datos, pero la tarjeta del dataset con acceso restringido no contiene campo de licencia, por lo que TTSFree4U clasifica estas voces como restringidas o sin clarificar hasta confirmar los terminos de ANV.

La conversion realizada para este repositorio aplica cuantizacion int8 solo de pesos mediante nodos DequantizeLinear por tensor, manteniendo intacto el grafo de computo en fp32. El espejo no ha sido modificado respecto al origen y conserva las revisiones fijadas: `2bc6150afc930ac1c18a3ddc7667b1fd0c818751`.

## Capacidades

- Sintesis de voz (text-to-speech) en idioma kalenjin.
- Conversion a texto de entrada en grafias kalenjin con soporte de cambio de codigo al ingles mediante el lexico derivado de misaki.
- Inferencia en CPU y en WebAssembly dentro del navegador con el fichero ONNX int8.
- Ejecucion en WebGPU usando el grafo fp32 original.
- Verificacion de integridad mediante SHA-256 del fichero publicado: `fa3a82952a25ec1014c67d53c2f88d5a779be019843ff8d96b4f7a5257ae7ea9`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, vision ni audio en tiempo real.

## Casos de uso

- **Sintesis de voz en el navegador para locuciones en kalenjin**: el fichero ONNX int8 puede descargarse y ejecutarse en CPU o WASM, lo que permite ofrecer lectura en voz alta de contenido en kalenjin sin enviar texto a un servidor.
- **Locucion de articulos y noticias en kalenjin**: el modelo TTS de 82 millones de parametros tiene un coste de inferencia bajo en CPU, adecuado para generar audio de articulos completos en un backend sin GPU.
- **Accesibilidad para hablantes de kalenjin**: lectores de pantalla y asistentes de voz que necesiten una voz nativa en este idioma pueden integrar este modelo como motor TTS.
- **Prototipado de aplicaciones WebGPU**: el repositorio publica el flujo completo (int8 para CPU/WASM y fp32 para WebGPU), lo que sirve como ejemplo de despliegue dual de un TTS en navegador.
- **Generacion de contenido educativo en audio**: cursos, guiones y materiales didacticos en kalenjin pueden convertirse a voz de forma reproducible gracias a la fijacion de revisiones y al SHA-256 del fichero.
- **Doblaje de material de cambio de codigo kalenjin-ingles**: el lexico derivado de misaki permite manejar fragmentos en ingles dentro de textos en kalenjin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero ONNX int8 ocupa 82.449.404 bytes, por lo que el uso de memoria en CPU/WASM es de la misma magnitud.
- GPU recomendadas: no disponible; el grafo fp32 se usa en WebGPU y el int8 en CPU/WASM.
- Cabe en consumer GPU: no disponible; en CPU y navegador es el modo previsto por el proyecto.
- Opciones de despliegue: ONNX Runtime en CPU o WebAssembly; WebGPU con el grafo fp32 original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ttsfree/mirror-ttsfree-kakara-kalenjin-onnx | 82 millones | no disponible | no disponible | Apache-2.0 (dataset ANV sin verificar) | Hugging Face |
| Kokoro-82M (hexgrad) | 82 millones | no disponible | no disponible | Apache-2.0 | Hugging Face |
| KalenjinAI/kakara | 82 millones | no disponible | no disponible | Apache-2.0 (card) | Hugging Face |

## Limitaciones y advertencias

- Los derechos sobre el dataset ANV Kalenjin no estan verificados: la card declara CC BY 4.0, pero la tarjeta del dataset con acceso restringido no incluye campo de licencia.
- TTSFree4U clasifica estas voces como "restringidas o sin clarificar" y las elimina antes de cualquier uso comercial del sitio; se recomienda retirarlas o licenciarlas antes de publicidad, planes de pago o donaciones.
- Aunque la card y el repositorio declaran Apache-2.0, el propio espejo advierte que el uso comercial queda condicionado a la confirmacion de los terminos de ANV.
- No se han publicado benchmarks ni evaluaciones objetivas de calidad de la voz en kalenjin.
- La model card no documenta sesgos, riesgo de alucinacion ni cobertura linguistica fuera de kalenjin y el cambio de codigo al ingles.
- El espejo no anade ninguna licencia nueva: todos los derechos sobre los pesos subyacentes permanecen en los autores originales.
- Los nombres de visualizacion de las voces han sido asignados por el proyecto TTSFree4U, no por los autores originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ttsfree/mirror-ttsfree-kakara-kalenjin-onnx
- Repositorio de origen: https://huggingface.co/ttsfree/kakara-kalenjin-onnx
- Modelo base Kakara: https://huggingface.co/KalenjinAI/kakara
- Proyecto TTSFree4U: https://ttsfree4u.vercel.app
- TTSFree: https://ttsfree.com/
- TTSFree: https://ttsfree.net/en
- TTSFree India: https://ttsfree.in/
