# rzhugging/ssolutions

## Resumen

`rzhugging/ssolutions` no es un modelo de inteligencia artificial, sino un repositorio de Hugging Face que empaqueta un conjunto de herramientas de seguridad open source para su despliegue en redes aisladas (air-gapped). El autor, `rzhugging`, distribuye en un único bundle de 18,5 GB los instaladores, dependencias, código fuente y documentación de cuatro productos: Wazuh 4.14.11 (SIEM/XDR), Security Onion 3.4.0-20261102 (IDS y captura de paquetes), OPNsense 26.7 (firewall e IPS en línea) y Velociraptor 0.77.4 (forense y respuesta a incidentes en endpoints).

El problema que resuelve es la distribución de software de seguridad en entornos sin conectividad a internet, donde no es posible descargar paquetes desde repositorios oficiales. El repositorio incluye checksums SHA256 de todos los ficheros y documentación para verificar la integridad antes y después del traslado a medios extraíbles.

Es relevante para equipos de operaciones de seguridad (SOC, blue team) que trabajan en infraestructuras críticas, entornos OT/ICS o instalaciones clasificadas donde el tráfico saliente está bloqueado. No contiene pesos de modelo, arquitectura de red neuronal ni pipeline de inferencia; por tanto, las secciones de especificaciones técnicas, arquitectura, capacidades y benchmarks se adaptan a la naturaleza real del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (bundle de herramientas de seguridad, no es un modelo de IA) |
| Parametros totales | No aplica |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (documentacion de los productos, presumiblemente en ingles) |
| Licencia | Mixta: GPLv2 (Wazuh, Security Onion), BSD 2-clause (OPNsense), AGPLv3 (Velociraptor); ver LICENSES.md |
| Formato de pesos | No aplica (instaladores, paquetes deb/rpm, imagenes ISO, codigo fuente) |
| Tamano del repositorio | 18,5 GB |
| Productos incluidos | Wazuh 4.14.11, Security Onion 3.4.0-20261102, OPNsense 26.7 (imagen) / 26.7.11 (fuente), Velociraptor 0.77.4 |
| Verificacion de integridad | SHA256SUMS.txt con checksums de todos los ficheros |
| Fecha de creacion | 2026-12-09 |
| Ultima actualizacion | 2026-12-09 |

## Arquitectura y entrenamiento

No es un modelo entrenado. La "arquitectura" del repositorio es una estructura de directorios por producto (`wazuh/`, `security-onion/`, `opnsense/`, `velociraptor/`), cada uno con subcarpetas `installer/`, `offline-deb/`, `offline-rpm/`, `agents/`, `cti/`, `source/`, `iso/`, `image/` o `bin/` segun corresponda, ademas de ficheros `README.md`, `INSTALL.md`, `USAGE.md` y, en el caso de Wazuh, `BUILD-FROM-SOURCE.md`.

Cada carpeta incluye el código fuente correspondiente a la etiqueta de release exacta de los binarios distribuidos, de modo que los cambios locales puedan compilarse y compararse contra lo instalado. La documentación transversal se organiza en `docs/airgap-transfer.md` (procedimiento de traslado seguro de ficheros y actualizaciones al entorno aislado) y `docs/customization.md` (dónde y cómo modificar cada producto). No hay datos de entrenamiento, RLHF, DPO ni innovaciones de inferencia que reportar.

## Capacidades

- Monitorización de seguridad de servidores y estaciones de trabajo mediante agentes Wazuh: logs, integridad de ficheros, detección de vulnerabilidades, auditoría de configuración y respuesta activa (bloqueo de IP, terminación de procesos).
- Detección de intrusiones en red con Suricata, metadatos de red con Zeek, captura completa de paquetes (PCAP), hunting y gestión de casos a través de Security Onion.
- Firewall perimetral y segmentación de red con IPS en línea (Suricata) y VPN mediante OPNsense.
- Forense en vivo, threat hunting y respuesta a incidentes en endpoints mediante consultas VQL de Velociraptor.
- Instalación y operación completamente offline: todos los paquetes, dependencias e instaladores están incluidos.
- Verificación criptográfica de integridad de todos los ficheros del bundle mediante SHA256.
- Personalización del código fuente de cada producto incluido.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni modo thinking: no es un modelo de lenguaje.

## Casos de uso

- Despliegue de un SIEM en una red clasificada: Wazuh se instala con sus paquetes deb/rpm offline y sus agentes se distribuyen a los hosts, permitiendo centralizar logs y alertas sin que ningún equipo necesite salida a internet.
- Construcción de un SOC en una instalación OT/ICS: Security Onion se despliega desde la ISO incluida y se conecta a un puerto SPAN del switch core para detección de intrusiones y captura de paquetes, sin depender de repositorios externos.
- Segmentación de red en infraestructura crítica: OPNsense se instala desde la imagen 26.7 en el borde y entre segmentos, con IPS en línea, sin necesidad de descargar actualizaciones de firmas durante la instalación inicial.
- Respuesta a incidentes en endpoints aislados: Velociraptor se despliega con su binario y código fuente incluidos para realizar forense en vivo y hunting en máquinas que no pueden comunicarse con servicios cloud.
- Auditoría de cumplimiento en entornos regulados: la combinación de Wazuh (integridad de ficheros y auditoría de configuración) y Security Onion (registro de tráfico) permite generar evidencia sin exponer la red.
- Actualización controlada de firmas y reglas: el procedimiento de `docs/airgap-transfer.md` permite introducir periódicamente nuevas reglas de Suricata, CTI de Wazuh y firmas de vulnerabilidades mediante medios extraíbles verificados con checksums.
- Formación y laboratorios de blue team: el bundle completo permite montar un entorno de prácticas de seguridad con las cuatro herramientas sin conectividad, útil para entrenamiento interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de IA, no aplican métricas como MMLU, HumanEval o GSM8K. El rendimiento vendrá determinado por cada producto incluido (por ejemplo, throughput de Suricata o latencia de indexación de Wazuh) y por el hardware del despliegue, no por el bundle en sí.

## Requisitos de hardware

- El bundle en sí no requiere hardware específico más allá de espacio en disco: 18,5 GB para el repositorio completo, más el espacio de instalación de cada producto.
- Wazuh: servidor con CPU de varios núcleos, 8-16 GB de RAM recomendados para manager, indexer y dashboard en un mismo host; disco SSD para el indexer.
- Security Onion: requisitos elevados por la captura de paquetes y el almacenamiento de PCAP; se recomienda hardware dedicado con NIC de sniffing y almacenamiento dimensionado según el volumen de tráfico y la retención deseada. Los requisitos exactos figuran en el `INSTALL.md` del producto.
- OPNsense: hardware de tipo appliance o VM con al menos 2 NICs; consumo moderado de CPU y RAM.
- Velociraptor: servidor con recursos moderados; los clientes consumen poca CPU y RAM en los endpoints.
- Opciones de despliegue: instalación nativa desde los paquetes e imágenes incluidos; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de cada producto y del dimensionamiento.

## Comparativa con modelos similares

No aplica una comparativa con modelos de IA. Como referencia de bundles alternativos de seguridad offline, la información disponible no incluye comparaciones con otros repositorios de Hugging Face de propósito similar; se indica "no disponible". Frente a la descarga individual desde los sitios oficiales de cada proyecto, este bundle aporta la ventaja de incluir dependencias y código fuente en un único paquete verificado, a costa de un tamaño mayor y de quedar desactualizado con el tiempo.

## Limitaciones y advertencias

- No es un modelo de IA: cualquier expectativa de generación de texto, razonamiento o inferencia es incorrecta.
- El bundle queda obsoleto con el tiempo: reglas, firmas y datos de vulnerabilidades requieren un plan de actualización periódica vía medios extraíbles, tal como se describe en `docs/airgap-transfer.md`.
- Las licencias son mixtas y deben revisarse producto a producto en `LICENSES.md`: GPLv2 (Wazuh, Security Onion, con Elastic License para el Elastic incluido), BSD 2-clause (OPNsense) y AGPLv3 (Velociraptor). El uso comercial está sujeto a los términos de cada licencia; la AGPLv3 de Velociraptor impone obligaciones si se ofrece como servicio en red.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la integridad del contenido más allá de los checksums publicados.
- La verificación de firmas del proveedor de cada producto debe realizarse según lo indicado en cada README; los checksums SHA256 del bundle solo garantizan que los ficheros no se han alterado desde su publicación, no su autenticidad original.
- No se dispone de información sobre idiomas de la documentación ni sobre el soporte de los productos incluidos.
- Riesgo de configuración insegura: un despliegue incorrecto de firewall o IPS en una red aislada puede generar falsos positivos o bloqueos no deseados; se recomienda probar en un entorno de laboratorio antes de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rzhugging/ssolutions
- Licencias del bundle: https://huggingface.co/rzhugging/ssolutions/blob/main/LICENSES.md
- Wazuh (proyecto oficial): https://wazuh.com
- Security Onion (proyecto oficial): https://securityonionsolutions.com
- OPNsense (proyecto oficial): https://opnsense.org
- Velociraptor (proyecto oficial): https://docs.velociraptor.app
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos específicos de este bundle.
