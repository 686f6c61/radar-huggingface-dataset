# orthoplan/ortho-ai-planner-apk

## Resumen

Ortho AI Planner es una aplicación Android distribuida a través de Hugging Face bajo el identificador `orthoplan/ortho-ai-planner-apk`. No se trata de un modelo de inteligencia artificial en sentido estricto, sino de un paquete APK firmado (v1.1) que actúa como cliente de una aplicación ortopédica de apoyo a la decisión clínica. El repositorio no contiene código fuente ni pesos: únicamente binarios de release firmados.

La aplicación se conecta exclusivamente al backend `https://orthoai-g4bc.onrender.com/` y requiere una contraseña de aplicación antes de enviar un caso. En modo gratuito, el contenido se envía a Google Gemini y puede utilizarse para mejorar sus productos, con imágenes desidentificadas. El propio autor la describe como herramienta de apoyo a la decisión en fase de borrador, sin búsqueda web en vivo y con fuentes que deben verificarse.

Su relevancia es limitada desde el punto de vista técnico: no hay información pública sobre arquitectura, entrenamiento, pesos ni benchmarks. Se documenta aquí como ficha de un artefacto de despliegue móvil, no de un modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto APK cliente; el modelo subyacente es Google Gemini en modo gratuito) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | APK firmado (no hay pesos del modelo en el repositorio) |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Version | v1.1 |
| Paquete Android | `com.orthoplan.app` |
| minSdk | 24 (Android 7.0+) |
| targetSdk | 36 |
| Backend | https://orthoai-g4bc.onrender.com/ |
| SHA-256 del APK | db1552b033fd58342865b92e273db62cc9c34a20ebf3d08de744eda4aad0cd11 |
| SHA-256 del certificado de firma | c2a845baeded6730cd9d5c57c56889188408908b9740a34a5df6d59e5ac74238 |
| Fecha de creacion | 2026-12-11 |
| Fecha de actualizacion | 2026-12-11 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo que da soporte a la aplicación. El repositorio solo distribuye compilaciones de release firmadas y el autor indica explícitamente que no hay código fuente en él. La model card señala que, en modo gratuito, el contenido se envía a Google Gemini y puede utilizarse para mejorar sus productos, con imágenes desidentificadas. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF, DPO u otras).

Tampoco se documenta ninguna innovación técnica propia: la aplicación actúa como cliente HTTP contra un backend alojado en Render, y el procesamiento se delega en un servicio externo.

## Capacidades

- Envío de casos clínicos ortopédicos al backend remoto mediante una contraseña de aplicación.
- Apoyo a la decisión en fase de borrador (draft decision-support), según la descripción del autor.
- Procesamiento de imágenes desidentificadas en modo gratuito a través de Google Gemini.
- Sin búsqueda web en vivo: las fuentes deben verificarse manualmente.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión local, audio ni modo de pensamiento.
- Soporte multilingüe: no disponible.

## Casos de uso

- Apoyo a la planificación ortopédica en consulta: el profesional introduce un caso y recibe un borrador de decisión que debe validar antes de usarlo clínicamente.
- Triaje preliminar de casos: la aplicación permite enviar información de un caso para obtener una orientación inicial antes de la revisión especializada.
- Documentación de casos con imágenes desidentificadas: el flujo de modo gratuito envía imágenes sin identificadores a Google Gemini, lo que facilita el uso en entornos donde la privacidad del paciente es crítica.
- Formación y discusión de casos: útil como apoyo docente para contrastar borradores de decisión con la opinión del tutor.
- Verificación de fuentes en revisiones: aunque no hay búsqueda web en vivo, el borrador generado puede servir como punto de partida para localizar literatura que el clínico debe confirmar.
- Integración en flujos móviles de hospital: al ser un APK para Android 7.0+, puede desplegarse en dispositivos de plantilla sin infraestructura adicional, siempre que el backend esté disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al ser una aplicación Android cliente, no requiere GPU local: la inferencia se ejecuta en el backend remoto (Google Gemini en modo gratuito) o en el servidor `orthoai-g4bc.onrender.com`.
- Dispositivo Android con versión 7.0 o superior (minSdk 24, targetSdk 36).
- Conectividad a internet obligatoria: la aplicación solo carga `https://orthoai-g4bc.onrender.com/`.
- VRAM estimada para inferencia: no aplica en el dispositivo cliente; no disponible para el backend.
- GPU recomendadas: no disponible.
- Opciones de despliegue: instalación directa del APK firmado; no se documentan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles; dependen del backend remoto y de la red del dispositivo.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la información proporcionada, ya que el artefacto es un APK cliente y no un modelo con pesos publicados.

## Limitaciones y advertencias

- No es un modelo de IA publicable: el repositorio solo contiene binarios APK firmados, sin código fuente ni pesos.
- Licencia no disponible: no se especifican condiciones de uso comercial ni redistribución.
- En modo gratuito, el contenido se envía a Google Gemini y puede utilizarse para mejorar sus productos; solo se garantiza la desidentificación de imágenes, no del texto.
- El autor advierte de que la salida es un borrador de apoyo a la decisión y no una recomendación clínica validada.
- No hay búsqueda web en vivo: las fuentes citadas deben verificarse manualmente.
- Dependencia total de un backend externo alojado en Render y de un servicio de terceros (Google Gemini); una caída o cambio de política del proveedor afecta al funcionamiento.
- Requiere contraseña de aplicación para enviar casos, pero no se documenta el mecanismo de autenticación ni el cifrado en tránsito más allá del uso de HTTPS.
- Sin información sobre sesgos, alucinación, idiomas soportados ni límites de contexto.
- El APK está firmado con un certificado cuyo SHA-256 se publica; conviene verificarlo antes de instalar.
- Fechas de creación y actualización en 2026, lo que sugiere un artefacto reciente y sin historial de uso (0 descargas, 0 likes).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/orthoplan/ortho-ai-planner-apk
- Descarga directa del APK v1.1: https://huggingface.co/orthoplan/ortho-ai-planner-apk/resolve/main/Ortho-AI-Planner-v1.1.apk
- Backend de la aplicación: https://orthoai-g4bc.onrender.com/
