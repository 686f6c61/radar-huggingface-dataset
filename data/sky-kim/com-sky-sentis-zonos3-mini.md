# Sky-Kim/com.sky.sentis.zonos3-mini

## Resumen

`com.sky.sentis.zonos3-mini` es una conversion del modelo de sintesis de voz Zyphra/ZONOS3-Mini a un paquete de Unity Package Manager que permite ejecutar TTS en coreano directamente en el dispositivo mediante Unity Sentis (el motor de inferencia on-device de Unity). Incluye dos voces integradas (Seoyeon y Minjun), ocho presets de estilo de entrega (neutral, joy, sad, fear, anger, quiet, calm, confused) con intensidad ajustable, y una arquitectura recurrente de cuatro partes que genera diez codebooks retardados; el decoder ZAC keep2 devuelve PCM mono a 44,1 kHz.

La relevancia del paquete radica en que encapsula el tokenizador, el bucle de muestreo y la inferencia completa sin necesidad de un proceso Python, un plug-in de ONNX Runtime, un servicio de red ni una clave de API. Es una pieza de infraestructura practica para juegos y aplicaciones Unity que necesitan voces en coreano sin depender de la nube. El repositorio ocupa 1,1 GB y el modelo base es Zyphra/ZONOS3-Mini bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone recurrente de cuatro partes que genera diez codebooks retardados; decoder ZAC keep2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; limite de entrada de 80 unidades de codigo UTF-16 por llamada |
| Tipos de cuantizacion | no disponible (modelo precompilado para Sentis) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete Unity (Sentis / com.unity.ai.inference 2.6.1); directorios Models~ y Audio~ |
| Modelo base | Zyphra/ZONOS3-Mini |
| Frecuencia de salida | 44.100 Hz, muestras float mono |
| Voces integradas | Seoyeon, Minjun |
| Estilos | neutral, joy, sad, fear, anger, quiet, calm, confused |
| Backend | BackendType.GPUCompute por defecto; CPU y GPUCompute soportados |
| Semilla | Entero no negativo, por defecto 42 |

## Arquitectura y entrenamiento

El modelo base es ZONOS3-Mini de Zyphra; este repositorio no contiene informacion sobre los datos de entrenamiento originales (corpus, numero de tokens, uso de RLHF/DPO o composicion del dataset). El paquete documenta que la generacion se realiza mediante un backbone recurrente de cuatro partes que produce diez codebooks retardados, decodificados por el modulo ZAC keep2 a PCM mono de 44,1 kHz.

El wrapper en C# (`Zonos3MiniTts`) gestiona el tokenizador, el bucle de muestreo y la inferencia dentro del runtime de Unity sin proceso Python. El estilo se aplica mediante un vector de direccionamiento ("steering vector") que es cero en `neutral`; la intensidad por defecto es 1 para el resto de estilos, con rango aceptado de 0 a 1.5.

## Capacidades

- Sintesis de voz en coreano a 44,1 kHz mono a partir de texto plano en caracteres coreanos.
- Dos voces integradas: Seoyeon y Minjun.
- Ocho presets de estilo de entrega (neutral, joy, sad, fear, anger, quiet, calm, confused) con intensidad ajustable de 0 a 1.5.
- Generacion con semilla controlable (entero no negativo) para reproducibilidad parcial.
- Inferencia completamente on-device: sin proceso Python, sin ONNX Runtime plug-in, sin servicio de red ni clave de API.
- Cancelacion mediante `CancellationToken` y callback `onProgress` que informa del numero de tramas de codec generadas.
- Modo bloqueante (`SynthesizeBlocking`) y asincrono con yielding entre lotes de pasos del modelo.
- Ejecucion en hilo principal de Unity; el backend conmuta a CPU si no hay compute shaders o el dispositivo grafico es nulo.
- No soporta streaming de audio ni devuelve marcas de tiempo por palabra.

## Casos de uso

- Dialogos de juego en coreano: el paquete permite generar lineas de voz en tiempo de ejecucion o pregenerarlas dentro del Editor de Unity con dos voces y ocho estilos, sin salir del pipeline de asset.
- Preproduccion y prototipado de audio: con `Zonos3MiniTtsExample` en un GameObject con AudioListener se puede iterar rapidamente sobre texto, voz y estilo desde el Inspector antes de contratar grabaciones profesionales.
- Personajes no jugadores con expresion dinamica: aplicar distintos presets (`joy`, `fear`, `anger`) a lineas cortas (hasta 80 unidades UTF-16) para adaptar la entrega al contexto narrativo.
- Aplicaciones de accesibilidad o lectura en coreano en dispositivos: la ejecucion on-device sin red ni API evita costes por peticion y funciona en entornos sin conectividad.
- Localizacion y pruebas de idioma: generar lineas de voz coreanas para validar UX y ritmo antes de la localizacion definitiva del producto.
- Sistemas de aviso o notificacion en tiempo real: sintetizar frases cortas con voz y estilo coherentes en aplicaciones Unity de escritorio o movil usando el backend GPUCompute.
- Animaciones y secuencias con fidelidad consistente: fijar la semilla (por defecto 42) y reutilizar una instancia cargada del sintetizador para mantener el timbre entre lineas de un mismo personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Espacio en disco: 1.070,4 MB de datos de modelo, mas espacio adicional para Git LFS y la cache de paquetes de Unity.
- Memoria RAM/VRAM: la memoria durante la sintesis es superior al tamano en disco; no se cuantifica el consumo exacto.
- Backend por defecto: `BackendType.GPUCompute`; tambien soporta CPU, al que conmuta si no hay compute shaders o el dispositivo grafico es nulo.
- GPU recomendadas: no disponible. En pruebas del autor, GPUCompute fue mas rapido en una GPU ociosa y sensible a actividad grafica concurrente.
- Despliegue: Unity 6 con Git LFS habilitado; instalacion via Git URL del paquete o entrada en `dependencies` de `Packages/manifest.json`. En builds de jugador, las pesas se despliegan en `StreamingAssets/com.sky.sentis.zonos3-mini/` (se puede desactivar con la define `SKY_ZONOS3_MINI_NO_AUTO_COPY`).
- Dependencias: `com.unity.ai.inference` 2.6.1 y `com.unity.nuget.newtonsoft-json` 3.2.2.
- Latencia y throughput: no disponibles de forma cuantitativa; el muestreo puede divergir entre dispositivos y backends.

## Comparativa con modelos similares

| Modelo | Enfoque | Idiomas | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| com.sky.sentis.zonos3-mini | Paquete Unity Sentis sobre ZONOS3-Mini | Coreano | Apache-2.0 | Unity Package Manager (Git URL) | On-device, sin Python ni red; 2 voces, 8 estilos |
| Zyphra/ZONOS3-Mini | Modelo base TTS | no disponible en la informacion | no disponible en la informacion | Hugging Face | Requiere stack de inferencia propio |
| Otros TTS on-device para Unity | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Entrada limitada a 80 unidades de codigo UTF-16 por llamada; los textos largos deben trocearse por frases, con numeros, fechas y abreviaturas escritos tal como se pronuncian.
- No devuelve streaming de audio ni marcas de tiempo por palabra; la API entrega la forma de onda completa.
- El muestreo puede divergir entre dispositivos y backends, por lo que no se garantiza reproducibilidad exacta con la misma semilla.
- Estilos con intensidad alta pueden alterar el timbre, omitir silabas, cortar la linea antes de tiempo o anadir sonidos; se recomienda empezar con intensidad 0.7 antes de subir.
- Caso documentado: `Minjun` con `confused` a intensidad 1.15 devolvio audio casi silencioso para la semilla 42; el wrapper rechaza salidas silenciosas o muy cortas.
- Se recomienda usar Seoyeon por defecto, intensidad moderada y escuchar la toma completa antes de usarla en produccion.
- La interjeccion "쉿" resulto poco fiable y el preset `quiet` puede conservar sonoridad.
- GPUCompute es sensible a actividad grafica concurrente; el rendimiento puede degradarse bajo carga de render.
- Solo coreano; no hay soporte multilingue declarado.
- Uso comercial permitido por la licencia Apache-2.0; debe conservarse el texto de licencia incluido en el paquete.
- Requiere Unity 6 y Git LFS; si los ficheros se resolvieron como punteros LFS, la herramienta de verificacion del paquete detectara ficheros faltantes o truncados.

## Enlaces

- Hugging Face (repositorio del paquete): https://huggingface.co/Sky-Kim/com.sky.sentis.zonos3-mini
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Instalacion via Git URL: https://huggingface.co/Sky-Kim/com.sky.sentis.zonos3-mini.git#v0.1.0
- Muestras de audio: https://huggingface.co/Sky-Kim/com.sky.sentis.zonos3-mini/tree/main/Audio~
- Git LFS: https://git-lfs.com/
