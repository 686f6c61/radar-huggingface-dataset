# othmastar/adam-assistant-models-v1

## Resumen
Adam Assistant (آدم) es un paquete de modelos y aplicación móvil publicado por el usuario othmastar en Hugging Face. El repositorio, de 5,7 GB, contiene pesos de modelos cifrados con AES-256-GCM en segmentos de 64 MB, junto con un catálogo (`catalog.json`) que define rutas, enlaces, tamanos y huellas SHA-256, y una aplicación Android firmada (APK de 62 MB, versión 1.2.1-b135, arm64, Android 8+). El conjunto esta disenado para funcionar en local: la descarga inicial de 5,25 GB requiere conexion a internet, pero despues la inferencia opera sin conexion.

El modelo resuelve el caso de un asistente personal en dispositivo movil con acceso opcional a archivos y microfono, orientado a un publico araboparlante segun el idioma de la model card. Sin embargo, la informacion publica es extremadamente limitada: no se especifican arquitectura, numero de parametros, longitud de contexto, licencia ni idiomas soportados de forma explicita. La relevancia actual es limitada y de nicho: se trata de un artefacto de distribucion (modelo empaquetado con app) mas que de un modelo documentado de forma convencional, lo que dificulta su evaluacion tecnica y su reutilizacion fuera del ecosistema Android previsto.

La ficha que sigue refleja exclusivamente lo que puede extraerse de la informacion disponible; los campos no documentados se marcan como "no disponible" en lugar de inferirse.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos cifrados AES-256-GCM en segmentos de 64 MB) |
| Idiomas soportados | no disponible (la model card esta redactada en arabe) |
| Licencia | no disponible |
| Formato de pesos | pesos cifrados AES-256-GCM con verificacion SHA-256; no se indica safetensors, GGUF ni otro formato estandar |
| Tamano del repositorio | 5,7 GB |
| Tamano de descarga inicial | 5,25 GB |
| Plataforma de ejecucion | Android 8+ (arm64), RAM 6 GB+ (referencia 8 GB), 12 GB libres |

## Arquitectura y entrenamiento
No se dispone de informacion sobre la arquitectura del modelo (transformer, MoE, SSM u otra), el numero de parametros, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card no documenta estos aspectos.

La unica informacion tecnica disponible se refiere al empaquetado y la distribucion: los pesos se almacenan cifrados con AES-256-GCM en bloques de 64 MB, la aplicacion los descifra en el dispositivo y verifica la integridad mediante SHA-256 tras la descarga. El catalogo `catalog.json` actua como manifiesto con rutas, enlaces, tamanos y huellas. No se detalla ningun mecanismo de inferencia, decodificacion especulativa ni optimizacion de atencion.

## Capacidades
- Asistente personal en dispositivo movil: la model card describe un flujo de "centro de reparacion" con "escaneo y descarga de modelos", orientado a un uso de asistencia general.
- Acceso opcional a archivos y microfono: las permisos de "acceso a todos los archivos" y microfono son opcionales tras la instalacion, lo que sugiere capacidades de lectura de ficheros y entrada de voz.
- Funcionamiento sin conexion tras la descarga inicial: la inferencia se ejecuta en local en el dispositivo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (la documentacion esta en arabe; no se confirman otros idiomas).
- Capacidades especiales (vision, audio, modo de razonamiento): no disponible, aunque el permiso de microfono sugiere entrada de audio.

## Casos de uso
- Asistente personal sin conexion en Android: el paquete esta pensado para instalarse como APK y operar en local tras descargar los 5,25 GB iniciales, adecuado para usuarios que necesitan privacidad y no quieren depender de la nube.
- Gestion de archivos asistida por voz: con los permisos de archivos y microfono activados, el asistente puede recibir ordenes habladas y operar sobre el almacenamiento del dispositivo.
- Escenarios con conectividad intermitente: el diseno offline-first lo hace util en entornos sin red estable una vez completada la instalacion.
- Despliegue en dispositivos de gama media-alta: los requisitos de 6-8 GB de RAM y 12 GB libres encajan en telefonos Android modernos de gama media y alta.
- Distribucion controlada de modelos: el esquema de cifrado AES-256-GCM con verificacion SHA-256 sirve como ejemplo de empaquetado seguro de pesos para aplicaciones moviles.
- Investigacion sobre asistentes en dispositivo: util como referencia de arquitectura de distribucion (catalogo, descarga segmentada, descifrado en cliente), no como modelo de proposito general evaluable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM: no aplicable directamente; el modelo se ejecuta en Android arm64, no en GPU de escritorio.
- RAM: 6 GB minimo, 8 GB recomendado en el dispositivo de referencia.
- Almacenamiento: 12 GB libres para descarga y descifrado; descarga inicial de 5,25 GB.
- GPU recomendadas: no disponible (no se documenta aceleracion por GPU en movil).
- Cabe en GPU de consumo (RTX 4090, etc.): no disponible; no se especifica un formato de pesos compatible con llama.cpp, vLLM, Ollama o TGI.
- Opciones de despliegue: aplicacion Android propia (APK adam-1.2.1-b135.apk); no se documentan otros runners.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Plataforma | Documentacion |
|---|---|---|---|---|---|
| Adam Assistant (othmastar) | no disponible | no disponible | no disponible | Android (APK) | minima (model card en arabe) |
| Gemma 2B / 7B (Google) | 2B / 7B | 8K | Gemma Terms | movil, servidor | extensa |
| Phi-3-mini (Microsoft) | 3,8B | 4K-128K | MIT | movil, servidor | extensa |
| Qwen2.5-1.5B / 3B (Alibaba) | 1,5B / 3B | 32K | Apache 2.0 | movil, servidor | extensa |

La comparacion es orientativa: los modelos alternativos son de pesos abiertos, con formatos estandar (safetensors, GGUF), licencias claras y benchmarks publicados, mientras que Adam Assistant no documenta ninguno de estos aspectos. No se dispone de datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias
- Ausencia total de datos tecnicos: no se documentan arquitectura, parametros, contexto, licencia ni idiomas, lo que impide una evaluacion rigurosa y su uso en produccion con garantias.
- Licencia no disponible: no puede confirmarse si se permite uso comercial; se desaconseja su integracion en productos sin aclaracion del autor.
- Pesos cifrados: los modelos estan cifrados con AES-256-GCM y solo se descifran mediante la aplicacion propietaria, lo que impide su uso con herramientas estandar (llama.cpp, vLLM, TGI) y limita la portabilidad.
- Permisos sensibles: la aplicacion solicita acceso a todos los archivos y microfono; aunque la model card los presenta como opcionales, implican riesgos de privacidad y de superficie de ataque.
- Riesgo de alucinacion: no evaluable sin benchmarks ni pruebas de comportamiento.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; la documentacion en arabe sugiere un enfoque regional, pero no se confirma.
- Madurez y trazabilidad: repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026, sin pipeline declarado ni comunidad que lo respalde; no hay evidencia de mantenimiento.
- Dependencia de un APK firmado: la actualizacion y el soporte dependen de un unico autor y de la distribucion del binario, con riesgos de seguridad si no se verifica la firma.

## Enlaces
- Hugging Face: https://huggingface.co/othmastar/adam-assistant-models-v1
- APK (referenciado en la model card): ./apk/adam-1.2.1-b135.apk
- Catalogo de modelos (referenciado en la model card): catalog.json
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la busqueda web.
