# Propolisa/gnm-webgpu-models

## Resumen
`Propolisa/gnm-webgpu-models` es un paquete de modelos convertidos para ejecutarse en el navegador mediante WebGPU (y de forma nativa sobre wgpu) con un motor escrito a mano. Incluye el modelo de forma de cabeza GNM Head de Google junto con sus predictores GLR v4 y GMR v4, que permiten que una webcam controle una cabeza 3D GNM completa en tiempo real sin servidor. El repositorio ocupa 1,9 GB y contiene cuatro variantes: GLR v4 vit_large (800 MB), GLR v4 edge_xxs (17 MB), GMR v4 vit_large (937 MB) y GNM Head (148 MB).

El problema que resuelve es el despliegue de seguimiento facial 3D y estimación de landmarks en el cliente, evitando el envío de vídeo a un servidor. La relevancia actual está en la combinación de modelos de visión de Google (GLR v4 y GMR v4) con un formato propio de grafos y pesos en float16/float32 pensado para WebGPU, con verificación de integridad mediante SHA-256 y comprobaciones de precisión frente a los modelos TFLite originales. La licencia es Apache 2.0 y el modelo base es `google/glr-v4` y `google/gmr-v4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLR v4 y GMR v4 (ViT large y edge_xxs) más GNM Head; motor WebGPU propio con grafo de operadores serializado en `graph.json` |
| Parametros totales | No disponible (el repositorio indica tamanos de fichero: 800 MB, 17 MB, 937 MB y 148 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | Pesos de matmul en float16; resto de constantes en float32; acumulacion float16 o float32 configurable |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario: `weights.bin` (little-endian) + `graph.json` + `reference.json`; GNM Head en `gnm.bin` + `gnm.json` + `mesh.json`; `manifest.json` con SHA-256 |

## Arquitectura y entrenamiento
El paquete no entrena modelos nuevos: convierte los modelos de Google GLR v4 (prediccion de 729 landmarks faciales y sus varianzas) y GMR v4 (prediccion de expresion de 383 dimensiones, rotaciones articulares 4x3x3, traslacion e identidad de 253 dimensiones) desde TFLite a un formato ejecutable por un motor WebGPU propio. Cada carpeta de modelo contiene un `graph.json` con los operadores en orden, formas y dtypes de cada tensor, entradas y salidas, y la ubicacion de cada constante en `weights.bin`. GNM Head se empaqueta aparte con template, bases de expresion e identidad, correctivos de pose, skinning, articulaciones y malla.

La innovacion tecnica principal es la portabilidad: el motor ejecuta los grafos en WebGPU (navegador) y en wgpu (nativo) sin dependencias de servidor. La precision del port se valida con `reference.json`, que incluye un recorte facial sintetico en base64 y las salidas del TFLite original. Segun la model card, el port WebGPU de GLR vit_large queda a 0,03 px de media (0,13 px maximo) sobre un recorte de 448 px con acumulacion float16, y a 0,008 px con float32; la identidad de GMR queda a 0,007 de TFLite.

## Capacidades
- Prediccion de 729 landmarks faciales en pixeles con varianzas (GLR v4, entrada 448x448 RGB).
- Prediccion de expresion (383), rotaciones articulares (4x3x3), traslacion e identidad (253) a partir de un recorte de 252x252 RGB (GMR v4).
- Reconstruccion de cabeza 3D GNM con template, bases de expresion e identidad, correctivos de pose, skinning, articulaciones y malla con topologia, UVs y etiquetas de partes.
- Regiones de contacto para labios y parpados, y vertices sobre los que se proyectan los landmarks de GLR.
- Ejecucion en navegador con WebGPU y de forma nativa con wgpu, sin servidor.
- Verificacion de integridad de descargas mediante `manifest.json` con SHA-256.
- No es un modelo de lenguaje: no ofrece generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso
- Seguimiento facial en tiempo real en el navegador: usar GLR edge_xxs (17 MB) para landmarks a baja latencia y GNM Head para dibujar la cabeza 3D en un canvas WebGPU, sin enviar video al servidor.
- Efectos de realidad aumentada en web: GMR v4 vit_large proporciona expresion, rotaciones articulares y traslacion para animar avatares o filtros sobre la malla GNM.
- Videollamadas y avatares en el cliente: el paquete permite animar un avatar 3D localmente con la malla y las bases de expresion de GNM, evitando subir video a un servidor.
- Aplicaciones de accesibilidad: control de interfaces mediante gestos y expresion facial detectados en el navegador con GLR y GMR, sin dependencia de servicios externos.
- Prototipado de investigacion en vision facial: el formato `graph.json` + `weights.bin` y el `reference.json` facilitan validar ports y comparar precision frente al TFLite original.
- Aplicaciones offline o de privacidad: al ejecutarse en el cliente con WebGPU, el video no sale del dispositivo, lo que encaja en escenarios con requisitos de privacidad estrictos.
- Verificacion de despliegues: usar `manifest.json` con SHA-256 para comprobar y cachear descargas en una CDN o en una PWA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad del port frente a TFLite: GLR vit_large a 0,03 px de media (0,13 px maximo) con acumulacion float16 y 0,008 px con float32; identidad de GMR a 0,007 de TFLite.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; los tamanos de fichero son 17 MB (GLR edge_xxs), 148 MB (GNM Head), 800 MB (GLR vit_large) y 937 MB (GMR vit_large), con pesos de matmul en float16.
- GPU recomendadas: no disponible; requiere un navegador o entorno con soporte WebGPU o wgpu.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: motor WebGPU propio en navegador y wgpu nativo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible; la model card indica ejecucion en tiempo real con webcam, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Propolisa/gnm-webgpu-models | Port WebGPU de GLR v4, GMR v4 y GNM Head | Recortes RGB 448x448 y 252x252 | 729 landmarks, expresion, pose, identidad, malla 3D | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| google/glr-v4 | Modelo original de landmarks | Recorte RGB 448x448 | 729 landmarks y varianzas | No disponible en la informacion | Hugging Face (modelo base) |
| google/gmr-v4 | Modelo original de reconstruccion | Recorte RGB 252x252 | Expresion, rotaciones, traslacion, identidad | No disponible en la informacion | Hugging Face (modelo base) |
| google/GNM | Modelo de forma de cabeza | No aplica | Template, bases, malla, skinning | Apache 2.0 | GitHub |

## Limitaciones y advertencias
- No es un modelo de lenguaje: no tiene contexto, generacion de texto ni capacidades multilingues.
- La model card no documenta sesgos; al ser modelos de vision facial, cabe esperar sesgos de dominio en iluminacion, oclusiones y diversidad facial no evaluados en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si errores de prediccion de landmarks y expresion fuera de la distribucion de entrenamiento.
- La precision reportada se mide sobre un unico recorte sintetico de `reference.json`, no sobre un conjunto amplio.
- Requiere soporte WebGPU o wgpu; no funcionara en navegadores o dispositivos sin esa capacidad.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse `LICENSE` y `NOTICE` y citarse el informe tecnico de GNM.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia de uso en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Propolisa/gnm-webgpu-models
- Modelo base GLR v4: https://huggingface.co/google/glr-v4
- Modelo base GMR v4: https://huggingface.co/google/gmr-v4
- Repositorio GNM: https://github.com/google/GNM
- Informe tecnico GNM: https://arxiv.org/abs/2607.23687
