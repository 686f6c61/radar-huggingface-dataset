# neonexustech/nexus-releases

## Resumen

NEXUS es un asistente de inteligencia artificial de escritorio desarrollado por NEONEXUS TECHNOLOGIES PRIVATE LIMITED (Goa, India) que se ejecuta de forma local en equipos Windows. El repositorio `neonexustech/nexus-releases` en Hugging Face no contiene pesos de modelo, sino los instaladores del producto (`NEXUS-Setup.exe` y `NexusHardwareCheck.exe`), con un tamano de repositorio de 0,1 GB.

El producto se presenta como un asistente privado con capacidades de voz, vision mediante webcam y control del ordenador. La distribucion es propietaria (`neonexus-proprietary`) y requiere una clave de licencia comprada en el sitio web del fabricante; el instalador descarga los modelos de IA (varios GB) en el momento de la instalacion.

No se publica informacion tecnica sobre la arquitectura, el tamano de los modelos subyacentes, la longitud de contexto ni los idiomas soportados. Esta ficha documenta unicamente los datos disponibles en el repositorio y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | neonexus-proprietary (license: other) |
| Formato de pesos | no disponible (el repositorio aloja instaladores `.exe`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo, el volumen o composicion de los datos de entrenamiento, ni sobre tecnicas de alineacion como RLHF o DPO. La model card solo indica que el instalador descarga los modelos de IA durante el proceso de instalacion, sin especificar su naturaleza.

El repositorio contiene exclusivamente binarios de instalacion para Windows, con un tamano total de 0,1 GB. Los pesos reales se descargan desde servidores del fabricante tras introducir una clave de licencia.

## Capacidades

- Conversacion por voz: la model card indica que el asistente "habla y escucha".
- Vision mediante webcam: se menciona explicitamente la capacidad de "ver a traves de tu webcam".
- Control del ordenador: el producto afirma poder controlar el PC del usuario.
- Ejecucion local: el procesamiento se realiza en el propio equipo Windows, sin depender de la nube segun la descripcion del fabricante.
- Comprobacion de hardware: utilidad `NexusHardwareCheck.exe` para verificar la compatibilidad del equipo antes de instalar.
- Descarga reanudable de modelos: el instalador reanuda la descarga de los modelos si se interrumpe.
- Soporte de tool calling, agentes, razonamiento multi-paso, matematicas o codigo: no disponible.

## Casos de uso

- Asistente personal por voz en Windows: el modelo puede gestionar interacciones habladas en local, lo que resulta adecuado para usuarios que priorizan la privacidad y no quieren enviar audio a servicios en la nube.
- Automatizacion de tareas del escritorio: la capacidad de controlar el ordenador permite lanzar aplicaciones, gestionar archivos o ejecutar acciones repetitivas desde instrucciones en lenguaje natural.
- Vigilancia o presencia mediante webcam: la vision por camara permite escenarios de deteccion de presencia o descripcion del entorno, siempre que el usuario acepte el uso de la camara.
- Entorno con requisitos de privacidad: al ejecutarse integramente en el PC, encaja en organizaciones o usuarios que no pueden enviar datos a APIs externas.
- Verificacion previa de compatibilidad: `NexusHardwareCheck.exe` permite a soporte tecnico o al usuario final validar RAM, disco y GPU antes de adquirir la licencia.
- Despliegue en equipos de gama media: con un minimo de 8 GB de RAM (16 GB recomendados) y 6-15 GB de disco libre, es viable en portatiles y sobremesas convencionales con Windows 10 (1809+) u 11 de 64 bits.
- Integracion en flujos de trabajo de oficina: la combinacion de voz, vision y control del escritorio permite asistencia en tareas de documentacion o gestion sin salir del sistema operativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Sistema operativo: Windows 10 (1809 o superior) o Windows 11, 64 bits.
- RAM: 8 GB minimo; 16 GB o mas recomendados.
- Disco: entre 6 y 15 GB libres para la instalacion y los modelos descargados.
- GPU: se recomienda una tarjeta grafica NVIDIA o AMD, sin modelo concreto especificado.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (solo se indica que se recomienda GPU NVIDIA/AMD).
- Opciones de despliegue: instalador propietario `NEXUS-Setup.exe`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica el modelo subyacente ni ofrece datos de rendimiento que permitan compararlo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Producto propietario: la licencia `neonexus-proprietary` restringe el uso, la redistribucion y la modificacion; es necesario adquirir una clave de licencia.
- El repositorio no contiene pesos ni codigo del modelo, solo instaladores binarios, lo que impide auditoria tecnica del funcionamiento interno.
- Requiere Windows exclusivamente; no hay soporte documentado para Linux o macOS.
- La descarga de modelos depende de servidores del fabricante y de una clave valida; sin conexion o sin licencia el producto no es funcional.
- Uso de webcam y control del escritorio: implica acceso a camara y permisos elevados sobre el sistema, con los riesgos de privacidad y seguridad asociados.
- El instalador puede activar avisos de SmartScreen ("Windows protected your PC"), lo que exige confirmacion manual del usuario.
- No se especifican sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma.
- Los modelos subyacentes y sus componentes de terceros se detallan solo en `THIRD-PARTY-NOTICES.txt` dentro de la aplicacion, no en el repositorio.
- Fecha de creacion del repositorio: 14 de diciembre de 2026; descargas y likes registrados: 0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neonexustech/nexus-releases
- Instalador: https://huggingface.co/neonexustech/nexus-releases/resolve/main/NEXUS-Setup.exe
- Comprobador de hardware: `NexusHardwareCheck.exe` (pestana Files del repositorio)
- Sitio web del fabricante para compra de licencias: no disponible en la informacion proporcionada.
